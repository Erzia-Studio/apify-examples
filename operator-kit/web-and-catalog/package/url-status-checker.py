roles = {'downloads': 'Content operations', 'latency': 'Performance engineering'}
import argparse
import base64
import hashlib
import json
import re
import sys
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path


class Hold(Exception):
    pass


def need(ok, why="invalid value"):
    if not ok:
        raise ValueError(why)


def full(ok, why="incomplete evidence"):
    if not ok:
        raise Hold(why)


def word(v):
    need(isinstance(v, str) and v.strip() == v and v)
    return v


def number(v):
    need(type(v) is int and v >= 0)
    return v


def stamp(v):
    t = datetime.fromisoformat(word(v).replace("Z", "+00:00"))
    need(t.tzinfo)
    return t


def unique(items):
    need(type(items) is list)
    full(items)
    need(len(set(items)) == len(items), "duplicate identity")
    return set(items)


def review(case, d):
    full(d["complete"] is True)
    rows = d["rows"]
    need(type(rows) is list)
    full(rows)
    issues = []
    if case in ("downloads", "latency", "devices", "archive"):
        url = word(d["url"])
        need(re.fullmatch(r"https://[a-z0-9.-]+/[A-Za-z0-9._/-]*", url))
        full(all(r["url"] == url for r in rows), "wrong scope")
        for r in rows:
            full(r["error"] is None and r["ok"] is True and
                 200 <= number(r["status"]) < 300, "unverified response")
            full(word(r["finalUrl"]) == url, "inspect changed destination")
        if case == "downloads":
            need(len(rows) == 1)
            actual = word(rows[0]["contentType"]).split(";")[0].lower().strip()
            full(actual)
            if actual != "application/pdf":
                issues.append({"replace": url, "served": actual, "expected": "application/pdf"})
        elif case == "latency":
            full(len(rows) == 3, "need three separate observations")
            unique([stamp(r["sampleAt"]) for r in rows])
            ms = sorted(number(r["responseTimeMs"]) for r in rows)[1]
            limit = number(d["limitMs"])
            need(limit > 0)
            if ms > limit:
                issues.append({"profile": url, "medianMs": ms, "limitMs": limit})
        else:
            wanted = {"mobile", "desktop"} if case == "devices" else {"desktop"}
            full(unique([word(r["device"]) for r in rows]) == wanted, "missing preset")
            for r in rows:
                full(r["format"] == "png" and number(r["sizeBytes"]) > 0)
                stamp(r["capturedAt"])
                file = word(r["file"])
                need(re.fullmatch(r"[A-Za-z0-9_-]+\.png", file))
                if r["stabilization"] != "full":
                    raise Hold("manual stabilization review for " + file)
                if case == "archive":
                    expected = word(r["sha256"])
                    need(re.fullmatch("[a-f0-9]{64}", expected))
                    blob = base64.b64decode(word(d["savedBase64"]), validate=True)
                    full(blob)
                    if len(blob) != r["sizeBytes"] or hashlib.sha256(blob).hexdigest() != expected:
                        issues.append({"retrieve_again": file, "source": url})
            if case == "devices":
                unique([r["file"] for r in rows])
                times = [stamp(r["capturedAt"]) for r in rows]
                if (max(times)-min(times)).total_seconds() > 600:
                    issues.append({"recapture_pair": url, "files": [r["file"] for r in rows]})
    elif case in ("routes", "industry"):
        full(d["nextCursor"] is None, "finish paging")
        requested = unique(d["numbers"])
        full(unique([word(r["companyNumber"]) for r in rows]) == requested,
             "unresolved company coverage")
        unique_dates = {(date.fromisoformat(r["registerDate"]), date.fromisoformat(r["companiesHouseDate"])) for r in rows}
        full(len(unique_dates) == 1 and rows[0]["registerDate"] == d["edition"], "mixed editions")
        for r in rows:
            company = r["companyNumber"]
            need(re.fullmatch("[A-Z0-9]{8}", company))
            basis = word(r["matchBasis"])
            field = "routes" if case == "routes" else "sicCodes"
            values = unique(r[field])
            for v in values:
                word(v)
                if case == "industry":
                    need(re.fullmatch("[0-9]{5}", v))
            target = word(d["required"])
            if case == "industry":
                need(re.fullmatch("[0-9]{5}", target))
            if target not in values:
                issues.append({"review": company, field: sorted(values), "requested": target,
                               "basis": basis, "register": r["registerDate"],
                               "reference": r["companiesHouseDate"]})
    else:
        cutoff = stamp(d["asOf"])
        plans = ["basic", "plus"] if case == "ladder" else ["basic"]
        prices = {}
        unique([word(r["evidence_id"]) for r in rows])
        for r in rows:
            key = r["key"]
            need(r["vertical"] == "catalog18" and key["operator"] == "demo" and key["region"] == "GB")
            full(r["status"] == "observed")
            channel, plan = r["channel"], key["plan"]
            need(channel in ("catalog", "partner_catalog") and plan in plans)
            need((channel, plan) not in prices)
            age = (cutoff-stamp(r["observed_at"])).total_seconds()
            need(age >= 0)
            v = r["values"]
            full(v["currency"] == "GBP" and v["billing_period"] == "month", "incompatible basis")
            need(re.fullmatch(r"[0-9]{1,8}(?:\.[0-9]{1,2})?", word(v["regular_price"])))
            prices[channel, plan] = Decimal(v["regular_price"])
            if age > 300:
                full(case == "refresh", "stale price")
                issues.append({"refresh": channel, "evidence": r["evidence_id"], "ageSeconds": age})
        full(len(prices) == 2*len(plans), "missing channel or tier")
        if case == "ladder":
            for channel in ("catalog", "partner_catalog"):
                delta = prices[channel, "plus"] - prices[channel, "basic"]
                if delta <= 0:
                    issues.append({"review": channel, "plusMinusBasicGBP": str(delta)})
    return {"case": case, "status": "REVIEW" if issues else "CLEAR", "role": roles[case],
            "checked": len(rows), "queue": issues}


def strict(pairs):
    need(len(dict(pairs)) == len(pairs))
    return dict(pairs)


parser = argparse.ArgumentParser()
parser.add_argument("--case", choices=roles, required=True)
parser.add_argument("--input", type=Path, required=True)
args = parser.parse_args()
try:
    data = json.loads(args.input.read_text(encoding="utf8"), object_pairs_hook=strict)
    need(data["case"] == args.case)
    result = review(args.case, data)
except (KeyError, Hold) as e:
    result = {"status": "HOLD", "reason": str(e), "role": roles[args.case]}
except (ValueError, OSError, TypeError, AttributeError, OverflowError):
    result = {"status": "INVALID", "reason": "Check file, types, identities and scope"}
print(json.dumps(result, indent=2))
sys.exit(2 if result["status"] in ("HOLD", "INVALID") else 0)
