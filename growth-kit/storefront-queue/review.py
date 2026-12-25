import json, sys, re, csv
from datetime import date, datetime
from decimal import Decimal


def require(value):
    if not value:
        raise ValueError()


def label(value):
    require(isinstance(value, str) and value.strip() == value and value)
    return value


def review(d):
    def stamp(t):
        dt = datetime.fromisoformat(label(t).replace('Z', '+00:00'))
        require(dt.tzinfo)
        return dt

    def safe(s, pattern=r'[A-Za-z0-9][A-Za-z0-9_-]*'):
        require(re.fullmatch(pattern, label(s)))
        return s

    report = stamp(d['asOf'])
    require(d['observations'])
    groups = {}
    for r in d['observations']:
        k = r['key']
        key = safe(k['operator']), safe(k['region'], '[A-Z]{2}'), safe(k['plan'])
        side = r['channel']
        require(side in ('catalog', 'partner_catalog') and r['vertical']=='catalog18')
        groups.setdefault(key, {}).setdefault(side, []).append(r)

    def read(rows):
        if len(rows) != 1:
            return None
        r = rows[0]
        try:
            require(r['status']=='observed' and 0 <= (report-stamp(r['observed_at'])).total_seconds() <= 300)
            v = r['values']
            return (safe(v['currency'], '[A-Z]{3}'),
                    safe(v['billing_period'], 'month|year'),
                    Decimal(safe(v['regular_price'], r'[0-9]+(?:[.][0-9]+)?')),
                    safe(r['evidence_id']))
        except (KeyError, TypeError, ValueError):
            return None

    out = [['operator','country','plan','issue','approved','storefront','source_row']]
    for key, pair in groups.items():
        a, b = [read(pair.get(s, [])) for s in ('catalog','partner_catalog')]
        if not a or not b or a[3] == b[3]:
            out.append([*key,'unresolved','','',b[3] if b else ''])
            continue
        for i, field in enumerate(('currency','period','price')):
            if a[i] != b[i]:
                out.append([*key,field,a[i],b[i],b[3]])
    return out


try:
    with open(sys.argv[1], encoding="utf8") as source:
        output = review(json.load(source))
    csv.writer(sys.stdout, lineterminator=chr(10)).writerows(output)
except (ValueError, KeyError, TypeError, IndexError, AttributeError, OSError):
    sys.exit("HOLD - check batch completeness and field types")
