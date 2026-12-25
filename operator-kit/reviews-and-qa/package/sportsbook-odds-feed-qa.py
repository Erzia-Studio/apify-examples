"""Offline review of a single authorized, complete batch."""
import argparse
import json
import re
from pathlib import Path

CASES = {'state-parity': ({'id': 'id',
                   'source': 'open|paused',
                   'replica': 'open|paused'},
                  'Feed QA'),
 'sequence-gap': ({'id': 'id', 'previous': 'int', 'current': 'int'},
                  'Data engineering')}


def require(test):
    if not test:
        raise ValueError


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result)
        result[key] = value
    return result


def evaluate(case, row):
    if case == "state-parity":
        if row["source"] != row["replica"]:
            return {"action": "inspect state propagation", "source": row["source"], "replica": row["replica"]}
    else:
        require(row["current"] > row["previous"])
        if row["current"] > row["previous"] + 1:
            return {"action": "inspect sequence", "from": row["previous"] + 1, "through": row["current"] - 1}


def analyze(case, data):
    fields, role = CASES[case]
    require(type(data) is dict)
    if data.get("authorized") is not True:
        return {"status": "blocked", "reason": "permission required"}
    if data.get("complete") is not True or not data.get("rows"):
        return {"status": "incomplete", "reason": "complete nonempty batch required"}
    require(set(data) == {"authorized", "complete", "rows"})
    rows = data["rows"]
    require(type(rows) is list and len(rows) <= 1000)
    seen = set()
    queue = []
    for row in rows:
        require(type(row) is dict)
        if any(row.get(k) is None for k in fields):
            return {"status": "incomplete", "reason": "missing measurement"}
        require(set(row) == set(fields))
        for k, kind in fields.items():
            value = row[k]
            if kind == "int":
                require(type(value) is int and 0 <= value <= 10**9)
            elif kind == "id":
                require(type(value) is str and re.fullmatch(r"[a-z0-9-]{1,40}", value))
            else:
                require(value in kind.split("|"))
        require(row["id"] not in seen)
        seen.add(row["id"])
        action = evaluate(case, row)
        if action:
            queue.append({"id": row["id"], **action})
    return {"case": case, "role": role, "checked": len(rows),
            "status": "review" if queue else "clear", "queue": queue}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, choices=CASES)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique)
        report = analyze(args.case, data)
    except (ValueError, OSError, TypeError, RecursionError):
        report = {"status": "invalid", "reason": "check file, fields, ranges and unique ids"}
    print(json.dumps(report, indent=2))
    return 0 if "queue" in report else 2


if __name__ == "__main__":
    raise SystemExit(main())
