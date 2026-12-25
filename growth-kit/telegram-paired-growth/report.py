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

    require(type(data["pairs"]) is list and data["pairs"])
    gains = []
    missing = decreases = 0
    for pair in data["pairs"]:
        require(type(pair) is list)
        early, late = pair
        for n in pair:
            if n is not None:
                count(n)
        if None in pair:
            missing += 1
        elif late < early:
            decreases += 1
        else:
            gains.append(late - early)
    return {"paired": len(gains), "missing": missing, "decreases": decreases,
            "mean_gain": sum(gains) / len(gains) if gains else None}


if __name__ == "__main__":
    try:
        result = report(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, OverflowError):
        sys.exit("Invalid or unauthorized input. Check input.json and the README.")
