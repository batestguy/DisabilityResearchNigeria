"""Unit tests for the reproducible BM25 vs. TF-IDF/LSA retrieval baseline."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from retrieval_baseline import (  # noqa: E402
    OUT_PATH,
    evaluate_topk,
    rank_with_ties,
    run_benchmark,
)


class TestRetrievalBaseline(unittest.TestCase):
    def test_recall_undefined_when_gold_empty(self) -> None:
        top = [{"provision_id": "S03:s.57"}, {"provision_id": "S03:s.27"}]
        metrics = evaluate_topk(top, gold=[], traps=["S03:s.57"])
        self.assertEqual(metrics["recall_at_5"], "undefined")
        self.assertEqual(metrics["precision_at_5"], 0.0)
        self.assertEqual(metrics["trap_hits_at_5"], ["S03:s.57"])

    def test_preserves_ties_deterministically(self) -> None:
        rows = rank_with_ties(["S03:s.2", "S03:s.1", "S03:s.3"], [1.0, 1.0, 0.5], top_k=3)
        self.assertEqual([r["provision_id"] for r in rows], ["S03:s.1", "S03:s.2", "S03:s.3"])
        self.assertTrue(rows[0]["tied"])
        self.assertTrue(rows[1]["tied"])
        self.assertFalse(rows[2]["tied"])
        self.assertEqual([r["rank"] for r in rows], [1, 1, 3])

    def test_deterministic_and_matches_saved_json(self) -> None:
        run1 = run_benchmark()
        run2 = run_benchmark()
        self.assertEqual(run1, run2)
        self.assertTrue(OUT_PATH.exists(), f"Missing {OUT_PATH}; run scripts/retrieval_baseline.py first")
        saved = json.loads(OUT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(saved, run1)


if __name__ == "__main__":
    unittest.main()
