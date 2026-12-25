import json
import sys
from pathlib import Path


def require(ok):
    if not ok:
        raise ValueError


def label(value):
    require(isinstance(value, str) and value.strip())
    return value


def count(value):
    require(type(value) is int and value >= 0)
    return value


def report(data):
    require(data["authorized"] is True)

    import re
    now = count(data["asOf"])
    ops = data["expected"]
    require(type(ops) is list and ops and type(data["rows"]) is list)
    issues = {label(op): set() for op in ops}
    require(len(issues) == len(ops))
    seen = set()
    for row in data["rows"]:
        require(type(row) is list)
        op, stamp, price = row
        require(op in issues)
        if op in seen:
            issues[op].add("duplicate")
        seen.add(op)
        if None in row:
            issues[op].add("incomplete")
        if stamp is not None:
            age = now - count(stamp)
            if age < 0 or age > 60:
                issues[op].add("future" if age < 0 else "stale")
        if price is not None:
            require(re.fullmatch(r"[0-9]{1,6}([.][0-9]{1,6})?", label(price)) and float(price) > 1)
    for op in set(ops) - seen:
        issues[op].add("missing")
    flags = {k: sorted(v) for k, v in issues.items() if v}
    return {"stage": not flags, "issues": flags}


if __name__ == "__main__":
    try:
        result = report(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, OverflowError):
        sys.exit("Invalid or unauthorized input. Check input.json and the README.")
