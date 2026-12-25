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
    targets = d['targets']
    rows = d['captures']
    require(targets and isinstance(rows, list) and len(rows) == len(targets))
    require(len({r['url'] for r in rows}) == len(rows))
    out = []
    for r in rows:
        url = label(r['url'])
        wanted = label(targets[url])
        final = r.get('finalUrl')
        reasons = []
        if r.get('ok') is not True or not r.get('file'):
            reasons.append('recapture')
        if r.get('device') != 'mobile':
            reasons.append('viewport')
        if final != wanted:
            reasons.append('destination')
        if r.get('stabilization') != 'full':
            reasons.append('stability')
        out.append(dict(release=label(d['release']), url=url, finalUrl=final,
                        file=r.get('file'), owner='QA' if reasons else 'DESIGN',
                        reasons=reasons))
    return out


try:
    with open(sys.argv[1], encoding="utf8") as source:
        output = review(json.load(source))
    print(json.dumps(output, indent=2))
except (ValueError, KeyError, TypeError, IndexError, AttributeError, OSError):
    sys.exit("HOLD - check batch completeness and field types")
