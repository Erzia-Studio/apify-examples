import csv
from datetime import datetime, date, timedelta
from decimal import Decimal
import json
from pathlib import Path
import re
import sys

SIDES = ("catalog", "partner_catalog")
HEADER = ("row_type", "product_id", "territory", "amount", "currency", "start_date")

def time(s):
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", s):
        raise ValueError("Use an ISO UTC timestamp with seconds.")
    return datetime.fromisoformat(s[:-1] + "+00:00")

def convert(manifest, streams):
    cutoff = time(manifest["asOf"])
    out, scopes, stamps = [], {}, []
    for side in SIDES:
        spec = manifest[side]
        snapshot = time(spec["captured_at"])
        stamps.append(snapshot)
        if not cutoff - timedelta(days=1) <= snapshot <= cutoff:
            raise ValueError("A capture is outside the allowed freshness window.")
        rows = spec["map"]
        if not isinstance(rows, list) or not 1 <= len(rows) <= 500:
            raise ValueError("Use 1 to 500 explicitly mapped keys per export.")
        inputs, keys = {}, {}
        for x in rows:
            pid, territory, operator, plan, currency, period = (x[k] for k in ("product_id", "territory", "operator", "plan", "currency", "billing_period"))
            src, key = (pid, territory), (operator, territory, plan)
            if (not all(isinstance(s,str) and s and s.strip()==s for s in (pid,operator,plan)) or
                not re.fullmatch("[A-Z]{2}",territory) or not re.fullmatch("[A-Z]{3}",currency) or
                period not in {"month", "year"} or src in inputs or key in keys):
                raise ValueError("Invalid or ambiguous price mapping.")
            inputs[src] = key,currency,period
            keys[key] = currency
        scopes[side]=keys
        reader=csv.DictReader(streams[side], strict=True)
        if tuple(reader.fieldnames or ()) != HEADER:
            raise ValueError("Expected normalized CSV training format; not a raw vendor import.")
        seen=set()
        for n, x in enumerate(reader,2):
            if None in x or any(not isinstance(v,str) or not v or v.strip()!=v for v in x.values()):
                raise ValueError(f"{side} row {n}: blank, malformed or missing value.")
            src = x["product_id"], x["territory"]
            if x["row_type"] != "regular_price" or src not in inputs or src in seen:
                raise ValueError(f"{side} row {n}: use mapped, unique regular prices only.")
            (operator,region,plan),currency,period=inputs[src]
            amount, starts=x["amount"],x["start_date"]
            if x["currency"]!=currency or not re.fullmatch(r"(0|[1-9][0-9]{0,11})(\.[0-9]{1,6})?",amount):
                raise ValueError(f"{side} row {n}: invalid decimal or currency.")
            if not re.fullmatch(r"\d{4}-\d\d-\d\d",starts) or date.fromisoformat(starts)>snapshot.date():
                raise ValueError(f"{side} row {n}: price not yet effective at capture.")
            seen.add(src)
            out.append(dict(vertical="catalog18",channel=side,key=dict(operator=operator,region=region,plan=plan),
                            observed_at=spec["captured_at"],evidence_id=f"{side}-row-{n}",status="observed",
                            values=dict(currency=currency,regular_price=format(Decimal(amount),"f"),billing_period=period)))
        if seen!=inputs.keys(): raise ValueError(f"{side}: incomplete expected scope.")
    if scopes["catalog"]!=scopes["partner_catalog"]: raise ValueError("Incompatible expected scope or currencies.")
    if abs(stamps[0]-stamps[1])>timedelta(minutes=5): raise ValueError("Snapshots are more than five minutes apart.")
    return dict(asOf=manifest["asOf"],observations=out)

if __name__=="__main__":
    try:
        if len(sys.argv)!=4: raise ValueError("Usage: python catalog_adapter.py manifest.json approved.csv partner.csv")
        files=[Path(x) for x in sys.argv[1:]]
        if any(not p.is_file() or p.stat().st_size>8*1024*1024 for p in files): raise ValueError("Each input must be a file up to 8 MiB.")
        m=json.loads(files[0].read_text(encoding="utf-8-sig"))
        with files[1].open(encoding="utf-8-sig",newline="") as a, files[2].open(encoding="utf-8-sig",newline="") as b:
            print(json.dumps(convert(m,dict(zip(SIDES,(a,b)))),indent=2))
    except (OSError,ValueError,TypeError,KeyError,csv.Error) as e:
        print(e,file=sys.stderr)
        sys.exit(2)
