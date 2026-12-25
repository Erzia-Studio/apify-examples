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

    require(type(data["rows"]) is list and data["rows"])
    groups = {}
    for row in data["rows"]:
        require(type(row) is list)
        version, stars, replied = row
        require(1 <= count(stars) <= 5 and type(replied) is bool)
        require(version is None or label(version) != "unassigned")
        if stars <= 2:
            group = groups.setdefault(version or "unassigned", {"negative": 0, "unanswered": 0})
            group["negative"] += 1
            group["unanswered"] += int(not replied)
    return {"versions": groups}


if __name__ == "__main__":
    try:
        result = report(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, OverflowError):
        sys.exit("Invalid or unauthorized input. Check input.json and the README.")
