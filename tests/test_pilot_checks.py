import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import retrieval_baseline as base
from build_reader_pack import write_pack
from retrieval_sensitivity import compare


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


class PilotChecks(unittest.TestCase):
    def test_pack(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            write_pack(folder)
            rows = read_rows(folder / "screening.csv")
            docs = base.load_domestic_corpus()
            for key in ("provision_id", "section_number", "text"):
                self.assertEqual([r[key] for r in rows], [d[key] for d in docs])
            self.assertTrue(all(r[q["id"]] == "" for r in rows for q in base.QUERIES))
            self.assertEqual(set(read_rows(folder / "questions.csv")[0]), {"id", "query"})
            duties = read_rows(folder / "duties.csv")
            self.assertEqual([(r["layer"], r["treaty_id"]) for r in duties],
                             [(l, f"S01:Art.24(2)({i})") for l in "AB" for i in "abcde"])

    def test_original_rankings(self):
        rows = list(compare(base.load_domestic_corpus()))
        self.assertEqual(len(rows), 42)
        stored = json.loads(base.OUT_PATH.read_text(encoding="utf-8"))
        for q in stored["queries"]:
            for method, key in (("BM25", "bm25"), ("LSA-32", "tfidf_lsa")):
                row = next(r for r in rows if r["query"] == q["id"] and r["method"] == method)
                self.assertEqual(row["top5"].split(), [d["provision_id"] for d in q[key]["top5"]])
                self.assertEqual(row["hits_at_5"], q[key]["metrics"]["hits_at_5"])
            if not q["gold"]:
                self.assertTrue(all(r["recall_at_5"] == "undefined" for r in rows if r["query"] == q["id"]))
