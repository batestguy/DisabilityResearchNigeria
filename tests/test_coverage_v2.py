"""Checks for stable provision IDs, source boundaries, and versioned rankings."""

from __future__ import annotations

import csv
import json
import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import build_coverage_v2 as v2
import retrieval_baseline as base


class TestCoverageV2(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.baseline = base.load_domestic_corpus()
        cls.expanded = [
            json.loads(line)
            for line in v2.CORPUS_PATH.read_text(encoding="utf-8").splitlines()
        ]
        cls.additions = cls.expanded[len(cls.baseline):]

    def test_baseline_records_and_new_provision_numbers(self) -> None:
        self.assertEqual(self.expanded[:len(self.baseline)], self.baseline)
        numbers = [12, 13, 14, 15, 16, 59, 60, 61, 62, 112, 125]
        self.assertEqual(
            [doc["provision_id"] for doc in self.additions],
            [f"S04:r.{number}" for number in numbers],
        )
        self.assertEqual(
            len({doc["provision_id"] for doc in self.expanded}), len(self.expanded)
        )
        for number, doc in zip(numbers, self.additions):
            self.assertEqual(doc["section_number"], f"Reg. {number}")
            self.assertEqual(set(doc), set(self.baseline[0]))
            self.assertTrue(doc["text"].startswith(f"{number}. "))
            self.assertEqual(re.findall(r"(?m)^(\d{1,3})\.\s", doc["text"]), [str(number)])

    def test_page_breaks_cross_references_and_marginal_headings(self) -> None:
        by_number = {doc["section_number"]: doc for doc in self.additions}
        checks = {
            "Reg. 15": ("B1355–B1356", "(d) have handrails", "stairs, top and bottom."),
            "Reg. 59": ("B1371–B1372", "(3) An accessible restroom", "audible signals."),
            "Reg. 60": ("B1372–B1373", "(6) The provision", "to these Regulations."),
            "Reg. 61": ("B1373", "from the\nfloor.", "600mm from the floor."),
            "Reg. 112": ("B1391", "instead of a platform lift", "to these Regulations."),
            "Reg. 125": ("B1395", "regulations 59 to 62", "washrooms located indoors."),
        }
        for number, (folio, phrase, end) in checks.items():
            record = by_number[number]
            self.assertIn(folio, record["page_ref"])
            self.assertIn(phrase, record["text"])
            self.assertTrue(record["text"].endswith(end))
            self.assertNotIn("Washbasins.", record["text"])
            self.assertNotIn("Restrooms\nand\nwashrooms.", record["text"])

    @unittest.skipUnless(v2.GAZETTE_PATH.is_file(), "Local Gazette PDF is unavailable")
    def test_extraction_matches_saved_records(self) -> None:
        self.assertEqual(v2.extract_s04_additions(), self.additions)

    def test_expanded_rankings_preserve_the_published_comparison(self) -> None:
        def by_key(path):
            with path.open(encoding="utf-8", newline="") as handle:
                return {
                    (row["query"], row["method"]): row
                    for row in csv.DictReader(handle)
                }

        baseline = by_key(v2.PREVIOUS_RANKINGS_PATH)
        revised = by_key(v2.RANKINGS_PATH)
        self.assertEqual(baseline.keys(), revised.keys())
        self.assertEqual(len(revised), 42)
        ids = {doc["provision_id"] for doc in self.expanded}
        added_ids = {doc["provision_id"] for doc in self.additions}
        for key, row in revised.items():
            self.assertEqual(row["baseline_top5"], baseline[key]["top5"])
            top = row["expanded_top5"].split()
            self.assertEqual(len(set(top)), 5)
            self.assertTrue(set(top) <= ids)
            self.assertEqual(
                row["newly_indexed_in_top5"].split(), [pid for pid in top if pid in added_ids]
            )
            self.assertTrue({"gold", "recall_at_5", "precision_at_5"}.isdisjoint(row))


if __name__ == "__main__":
    unittest.main()
