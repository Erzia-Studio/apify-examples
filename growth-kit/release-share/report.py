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

    old, new = data["before"], data["after"]
    require(label(old["scope"]) == new["scope"] and old["complete"] is True)

    def share(pair):
        require(type(pair) is list and len(pair) == 2)
        low, total = map(count, pair)
        require(low <= total)
        return low / total if total else None

    base = {k: share(old[k]) for k in ("android", "ios")}
    require(None not in base.values())
    hold = {"decision": "hold", "baseline": old}
    if new["complete"] is False:
        return hold
    require(new["complete"] is True)
    current = {k: share(new[k]) for k in base}
    if None in current.values():
        return hold
    delta = {k: round(100 * (current[k] - base[k]), 4) for k in base}
    return {"delta_pp": delta, "decision": "advance", "baseline": new}


if __name__ == "__main__":
    try:
        result = report(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, OverflowError):
        sys.exit("Invalid or unauthorized input. Check input.json and the README.")
