import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def reject_constant(text):
    raise ValueError(f"Invalid JSON constant: {text}")


def reject_duplicate_pairs(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON object key: {key}")
        obj[key] = value
    return obj


def load(path):
    return json.loads(path.read_text(encoding="utf-8"),
                      parse_constant=reject_constant,
                      object_pairs_hook=reject_duplicate_pairs)


def identity(row):
    return tuple(row["key"][k] for k in ("operator", "region", "plan"))


class PublicExampleContracts(unittest.TestCase):
    def test_json_files_are_strict(self):
        files = sorted(p for p in ROOT.rglob("*.json")
                       if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
                       and not p.is_symlink())
        self.assertTrue(files, "No public JSON examples found")
        for path in files:
            with self.subTest(path=path.relative_to(ROOT)):
                load(path)

    def test_shopify_redirect_labels(self):
        path = ROOT / "shopify-redirect-checklist" / "example.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            self.assertEqual(reader.fieldnames, [
                "old_url", "expected_url", "finalUrl", "status", "result"
            ])
            rows = list(reader)
        self.assertEqual(len({row["old_url"] for row in rows}), len(rows))
        self.assertTrue({"expected", "wrong_target", "broken", "unverified"} <=
                        {row["result"] for row in rows})
        for row in rows:
            with self.subTest(old_url=row["old_url"]):
                self.assertTrue(row["old_url"] and row["expected_url"])
                status = int(row["status"]) if row["status"].isdigit() else 0
                if not row["finalUrl"]:
                    value = "unverified"
                elif status in (404, 410):
                    value = "broken"
                elif 200 <= status < 300:
                    value = "expected" if row["expected_url"] == row["finalUrl"] else "wrong_target"
                else:
                    value = "unverified"
                self.assertEqual(row["result"], value)

    def test_catalog_join_and_evidence(self):
        root = ROOT / "subscription-catalog-qa"
        original = load(root / "input.json")["observations"]
        expected = load(root / "expected-output.json")
        index = {r["evidence_id"]: r for r in original}
        self.assertEqual(len(index), len(original))
        self.assertCountEqual([identity(r) for r in expected],
                              list({identity(r) for r in original}))
        seen = set()
        for row in expected:
            current = identity(row)
            with self.subTest(key=current):
                for channel, coverage in row["coverage"].items():
                    source = index[coverage["evidence_id"]]
                    seen.add(source["evidence_id"])
                    self.assertEqual(identity(source), current)
                    self.assertEqual(source["channel"], channel)
                    self.assertEqual(source["values"], coverage["values"])
        self.assertEqual(seen, set(index))

    def test_catalog_keeps_price_period_and_incomplete_separate(self):
        root = ROOT / "subscription-catalog-qa"
        output = {identity(r): r["comparisons"]["partner_catalog"]
                  for r in load(root / "expected-output.json")}
        self.assertEqual(output[("demo", "GB", "pro")]["different"], ["billing_period"])
        self.assertEqual(output[("demo", "US", "pro")]["different"], ["regular_price"])
        self.assertEqual(output[("demo", "US", "starter")]["status"], "incomplete")
        self.assertTrue(output[("demo", "US", "starter")]["unknown"])
