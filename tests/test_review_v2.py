import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_review_v2 import build, DATA


class TestReviewV2(unittest.TestCase):
    def test_blind_matched_forms(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build(root)

            def read(name):
                with (root / name).open(encoding="utf-8-sig", newline="") as f:
                    return list(csv.DictReader(f))

            units = read("01_combined.csv")
            duties = read("02_duties.csv")
            self.assertEqual(len(set(u["unit_id"] for u in units)), 9)
            self.assertEqual(len(duties), 45)
            for unit in units:
                self.assertFalse(unit["broader_rating"] or unit["narrower_rating"])
                self.assertEqual({d["treaty_id"] for d in duties if d["unit_id"] == unit["unit_id"]},
                                 {f"S01:Art.24(2)({l})" for l in "abcde"})
            self.assertTrue(all(d["rating"] == "" for d in duties))
            queries = read("03_queries.csv")
            self.assertEqual([q["id"] for q in queries], [f"Q{i}" for i in range(1, 8)])
            self.assertTrue(all(set(q) == {"id","query"} for q in queries))
            docs = list(map(json.loads, (DATA / "federal_provisions_v2.jsonl").read_text(encoding="utf8").splitlines()))
            rows = read("04_screening.csv")
            self.assertEqual([(d["provision_id"], d["section_number"], d["text"]) for d in docs],
                             [(d["provision_id"], d["section_number"], d["text"]) for d in rows])
            self.assertTrue(all(not r[q["id"]] for r in rows for q in queries))
            self.assertEqual(read("05_resolution.csv"), [])
