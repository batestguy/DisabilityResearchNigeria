"""Unit tests for build_state_feasibility.py governance guards and CSV output."""

from __future__ import annotations

import csv
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_state_feasibility import (  # noqa: E402
    NOT_YET_DOMESTICATED_SECONDARY,
    OUT_CSV,
    ZONE_BY_STATE,
    guard_public_only,
)

EXPECTED_COLUMNS = [
    "state",
    "state_code",
    "zone",
    "dhs2024_child_5_17_est",
    "dhs2024_child_5_17_ci_low",
    "dhs2024_child_5_17_ci_high",
    "dhs2024_child_5_17_n",
    "dhs2024_child_5_17_flag",
    "ndhs2024_women15plus_alot_pct",
    "ndhs2024_men15plus_alot_pct",
    "mpi_headcount_2022",
    "female_literacy_2021",
    "urban_share_2020",
    "population_2023",
    "domestication_status_secondary",
    "known_early_law_note",
    "source_caveat",
]


class TestBuildStateFeasibility(unittest.TestCase):
    def test_guard_refuses_restricted_paths(self) -> None:
        with self.assertRaises(ValueError):
            guard_public_only(Path("D:/Curb Cut Disability/data/restricted"))
        with self.assertRaises(ValueError):
            guard_public_only(Path("C:/tmp/restricted/sub"))

    def test_guard_rejects_missing_public_dir(self) -> None:
        missing = REPO_ROOT / "tests" / "_nonexistent_public_dir_for_test"
        with self.assertRaises(FileNotFoundError):
            guard_public_only(missing)

    def test_state_feasibility_csv_structure_and_counts(self) -> None:
        self.assertTrue(OUT_CSV.exists(), f"Missing {OUT_CSV}; run scripts/build_state_feasibility.py first")
        with OUT_CSV.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            self.assertEqual(reader.fieldnames, EXPECTED_COLUMNS)
            rows = list(reader)

        self.assertEqual(len(rows), 37)

        states = [r["state"] for r in rows]
        codes = [r["state_code"] for r in rows]
        self.assertEqual(len(set(states)), 37)
        self.assertEqual(len(set(codes)), 37)
        self.assertEqual(set(states), set(ZONE_BY_STATE.keys()))

        for row in rows:
            for col in EXPECTED_COLUMNS:
                self.assertTrue(
                    row[col] is not None and row[col].strip() != "",
                    f"Empty value in column {col} for state {row['state']}",
                )
            self.assertIn("no restricted microdata used", row["source_caveat"].lower())

        zones = {r["zone"] for r in rows}
        self.assertEqual(
            zones,
            {"North Central", "North East", "North West", "South East", "South South", "South West"},
        )

        domesticated = [r for r in rows if r["domestication_status_secondary"] == "Domesticated (secondary tracker)"]
        not_domesticated = [
            r for r in rows if r["domestication_status_secondary"] == "Not yet domesticated (secondary tracker)"
        ]
        self.assertEqual(len(domesticated), 26)
        self.assertEqual(len(not_domesticated), 11)
        self.assertEqual({r["state"] for r in not_domesticated}, NOT_YET_DOMESTICATED_SECONDARY)

        flags = [r["dhs2024_child_5_17_flag"] for r in rows]
        self.assertTrue(set(flags).issubset({"reliable", "review"}))
        self.assertEqual(flags.count("reliable"), 14)
        self.assertEqual(flags.count("review"), 23)


if __name__ == "__main__":
    unittest.main()
