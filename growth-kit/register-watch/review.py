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
    a, b = d['editions']
    require(date.fromisoformat(a['date']) < date.fromisoformat(b['date']))
    def norm(s):
        return ' '.join(label(s).casefold().split())

    def index(e):
        require(e['complete'] is True and e['rows'])
        result = {}
        for r in e['rows']:
            fields = [norm(r[k]) for k in ('town', 'county', 'route', 'rating')]
            result.setdefault(norm(r['name']), []).append(fields)
        return result

    old, new = index(a), index(b)
    require(d['watch'])
    queue = []
    for case in d['watch']:
        name = norm(case['name'])
        owner = label(case['owner'])
        x, y = old.get(name, []), new.get(name, [])
        if len(x) != 1 or len(y) != 1 or x != y:
            reason = 'missing' if not x or not y else (
                'ambiguous' if len(x)+len(y) > 2 else 'details changed')
            queue.append(dict(owner=owner, employer=case['name'], reason=reason,
                              earlier=a['date'], later=b['date']))
    return queue


try:
    with open(sys.argv[1], encoding="utf8") as source:
        output = review(json.load(source))
    print(json.dumps(output, indent=2))
except (ValueError, KeyError, TypeError, IndexError, AttributeError, OSError):
    sys.exit("HOLD - check batch completeness and field types")
