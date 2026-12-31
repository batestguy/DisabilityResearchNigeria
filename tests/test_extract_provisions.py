"""Tests verifying provision extraction preserves article/section numbers and key text."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from extract_provisions import parse_disability_act_sections  # noqa: E402

JSONL_PATH = REPO_ROOT / "data" / "processed" / "federal_provisions.jsonl"


class TestSyntheticParser(unittest.TestCase):
    def test_preserves_section_numbers_with_messy_whitespace(self) -> None:
        sample = (
            "Section\n  17\n:\n  Right to free education.\n#\n"
            "(1) A person with disability shall have an unfettered right.\n"
            "Section 18 : Inclusiveness of education. #\n"
            "(1) All public schools shall be inclusive.\n"
        )
        recs = parse_disability_act_sections(sample)
        self.assertEqual([r["provision_id"] for r in recs], ["S03:s.17", "S03:s.18"])
        self.assertEqual([r["section_number"] for r in recs], ["s. 17", "s. 18"])
        self.assertIn("unfettered right", recs[0]["text"])
        self.assertIn("All public schools", recs[1]["text"])


class TestExtractedProvisions(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not JSONL_PATH.exists():
            raise AssertionError(f"Run scripts/extract_provisions.py first; missing {JSONL_PATH}")
        cls.records = [
            json.loads(line)
            for line in JSONL_PATH.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        cls.by_id = {r["provision_id"]: r for r in cls.records}

    def test_no_duplicate_ids(self) -> None:
        self.assertEqual(len(self.records), len(self.by_id))

    def test_required_provision_numbers_preserved(self) -> None:
        required = [
            "S01:Art.2", "S01:Art.5", "S01:Art.9", "S01:Art.24",
            "S01:Art.24(2)(a)", "S01:Art.24(2)(b)", "S01:Art.24(2)(c)",
            "S01:Art.24(2)(d)", "S01:Art.24(2)(e)",
            "S03:s.1", "S03:s.17", "S03:s.18", "S03:s.19", "S03:s.20",
            "S03:s.27", "S03:s.38", "S03:s.57", "S03:s.58",
            "S04:r.1", "S04:r.2", "S04:r.155", "S04:r.168", "S04:r.169",
            "S05:s.6(6)(c)", "S05:s.12", "S05:s.18", "S05:s.42", "S05:s.46",
            "S06:s.10", "S06:s.15", "S06:s.16",
            "S12:s.1", "S12:s.2", "S12:s.3", "S12:s.4", "S12:s.6", "S12:s.15",
        ]
        missing = [pid for pid in required if pid not in self.by_id]
        self.assertEqual(missing, [], f"Missing required provisions: {missing}")

    def test_all_58_disability_act_sections_present(self) -> None:
        act_ids = {f"S03:s.{n}" for n in range(1, 59)}
        missing = sorted(act_ids - set(self.by_id.keys()))
        self.assertEqual(missing, [], f"Missing Disability Act sections: {missing}")

    def test_key_verbatim_phrases_intact(self) -> None:
        checks = [
            ("S03:s.17", "unfettered right to education"),
            ("S03:s.18", "at least a trained personnel"),
            ("S03:s.20", "most appropriate language, mode and means of communication"),
            ("S03:s.57", "reasonable accommodation"),
            ("S04:r.155", "Schools and other education centres shall comply"),
            ("S05:s.12", "No treaty between the Federation"),
            ("S05:s.18", "equal and adequate educational opportunities"),
            ("S06:s.15", "shall not apply to children with mental disabilities"),
            ("S01:Art.24(2)(c)", "Reasonable accommodation of the individual"),
            ("S01:Art.24(2)(e)", "Effective individualized support measures"),
            ("S12:s.2", "free, compulsory and universal basic education"),
            ("S12:s.3", "free of charge"),
            ("S12:s.15", "whether disabled or not"),
            ("S12:s.15", "disabled groups"),
        ]
        for pid, phrase in checks:
            self.assertIn(phrase.lower(), self.by_id[pid]["text"].lower(), f"{pid} missing phrase: {phrase}")


if __name__ == "__main__":
    unittest.main()
