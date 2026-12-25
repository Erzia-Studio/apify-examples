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

    approved, actual = data["approved"], data["snapshot"]
    for item in (approved, actual):
        require(type(item["key"]) is list and len(item["key"]) == 4)
        for part in item["key"]:
            label(part)
    require(approved["currency"] in ("EUR", "GBP"))
    count(approved["amount"])
    if actual["key"] != approved["key"] or any(actual.get(k) is None for k in ("amount", "currency")):
        return {"decision": "unknown"}
    require(actual["currency"] in ("EUR", "GBP"))
    count(actual["amount"])
    fields = [k for k in ("currency", "amount") if approved[k] != actual[k]]
    return {"decision": "review" if fields else "match", "differences": fields}


if __name__ == "__main__":
    try:
        result = report(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, OverflowError):
        sys.exit("Invalid or unauthorized input. Check input.json and the README.")
