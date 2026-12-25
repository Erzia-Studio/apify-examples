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

    a, b = label(data["reference"]), label(data["candidate"])
    require(a != b and isinstance(data["rows"], list))
    groups = {a: {}, b: {}}
    seen = set()
    for row in data["rows"]:
        require(type(row) is list)
        version, issue, stars = row
        require(version in groups and label(issue) and 1 <= count(stars) <= 5)
        seen.add(version)
        group = groups[version]
        group[issue] = group.get(issue, 0) + int(stars <= 2)
    require(len(seen) == 2)
    queue = sorted(k for k, n in groups[b].items() if n >= 2 and n > groups[a].get(k, 0))
    return {"low_by_build": groups, "reproduce": queue}


if __name__ == "__main__":
    try:
        result = report(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, OverflowError):
        sys.exit("Invalid or unauthorized input. Check input.json and the README.")
