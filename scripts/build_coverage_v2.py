"""Build the targeted S04 coverage expansion and rerank the original queries."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import numpy as np
import pymupdf
from sklearn.feature_extraction.text import TfidfVectorizer

import retrieval_baseline as base

PROCESSED_DIR = base.JSONL_PATH.parent
GAZETTE_PATH = base.REPO_ROOT / "data" / "raw" / "ncpwd_44_pdf.pdf"
CORPUS_PATH = PROCESSED_DIR / "federal_provisions_v2.jsonl"
PREVIOUS_RANKINGS_PATH = PROCESSED_DIR / "retrieval_sensitivity.csv"
RANKINGS_PATH = PROCESSED_DIR / "retrieval_sensitivity_v2.csv"

HEADINGS = {
    12: "Ramps",
    13: "Ramps with mounted handrails",
    14: "Tactile marking",
    15: "Stairs and steps",
    16: "Handrails on stairs",
    59: "Accessible restrooms",
    60: "Toilet",
    61: "Washbasins",
    62: "Accessible washrooms",
    112: "Interior ramps",
    125: "Restrooms and washrooms",
}
# Each group includes the next numbered provision as its closing boundary.
GROUPS = (
    (range(12, 18), range(15, 17)),
    (range(59, 64), range(31, 34)),
    (range(112, 114), (51,)),
    (range(125, 127), (55,)),
)
NUMBER = re.compile(r"^(\d{1,3})\.\s+")


def operative_lines(page: pymupdf.Page, pdf_page: int) -> list[str]:
    """Remove page headers and the alternating Gazette marginal headings."""
    left, right = (100, 449) if pdf_page % 2 else (165, 530)
    lines = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            x, y, _, _ = line["bbox"]
            if left <= x < right and y >= 90:
                value = "".join(span["text"] for span in line["spans"]).strip()
                if value:
                    lines.append((y, x, value))
    return [value for _, _, value in sorted(lines)]


def extract_s04_additions(path: Path = GAZETTE_PATH) -> list[dict]:
    records = []
    with pymupdf.open(path) as gazette:
        for numbers, pdf_pages in GROUPS:
            lines = []
            page_labels = {}
            for pdf_page in pdf_pages:
                page = gazette[pdf_page - 1]
                label = re.search(r"(?m)^B\s+(\d+)\b", page.get_text())
                if label is None:
                    raise ValueError(f"Missing Gazette folio on PDF page {pdf_page}")
                page_labels[pdf_page] = label.group(1)
                lines.extend((pdf_page, line) for line in operative_lines(page, pdf_page))
            markers = [
                (int(match.group(1)), i)
                for i, (_, line) in enumerate(lines)
                if (match := NUMBER.match(line))
            ]
            boundaries = [(number, i) for number, i in markers if number in numbers]
            if [number for number, _ in boundaries] != list(numbers):
                raise ValueError(f"Unexpected S04 regulation boundaries: {boundaries}")
            for (number, start), (_, stop) in zip(boundaries, boundaries[1:]):
                first_page, _ = lines[start]
                last_page, _ = lines[stop - 1]
                page_ref = f"PDF p. {first_page} / Gazette p. B{page_labels[first_page]}"
                if first_page != last_page:
                    page_ref = (
                        f"PDF pp. {first_page}–{last_page} / "
                        f"Gazette pp. B{page_labels[first_page]}–B{page_labels[last_page]}"
                    )
                records.append({
                    "provision_id": f"S04:r.{number}",
                    "source_id": "S04",
                    "instrument": "Persons with Disabilities (Accessibility) Regulations, 2023 (S.I. No. 51)",
                    "legal_status": "subsidiary_regulation",
                    "section_number": f"Reg. {number}",
                    "heading": HEADINGS[number],
                    "text": "\n".join(line for _, line in lines[start:stop]),
                    "page_ref": page_ref,
                    "source_file": "data/raw/ncpwd_44_pdf.pdf",
                })
    return records


def expanded_corpus() -> list[dict]:
    docs = base.load_domestic_corpus() + extract_s04_additions()
    ids = [doc["provision_id"] for doc in docs]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate provision IDs in expanded corpus")
    return docs


def rank_expanded_corpus(docs: list[dict], previous_ranks: dict) -> list[dict]:
    ids = [doc["provision_id"] for doc in docs]
    added_ids = {f"S04:r.{number}" for number in HEADINGS}
    texts = {doc["provision_id"]: f"{doc['heading']} {doc['text']}" for doc in docs}
    words = {pid: len(content.split()) for pid, content in texts.items()}
    tokens = [base.tokenize(texts[pid]) for pid in ids]
    vectorizer = TfidfVectorizer(analyzer=list)
    matrix = vectorizer.fit_transform(tokens)
    indexes = {k: base.build_lsa_index(tokens, k) for k in (8, 16, 32, 64)}
    rows = []
    for query in base.QUERIES:
        qt = base.tokenize(query["query"])
        scores = {
            "BM25": base.bm25_scores(qt, tokens),
            "TF-IDF": (matrix @ vectorizer.transform([qt]).T).toarray().ravel(),
        }
        for k, index in indexes.items():
            scores[f"LSA-{k}"] = base.lsa_scores(qt, *index)
        for method, values in scores.items():
            order = base.rank_with_ties(ids, values, 6)
            top = [row["provision_id"] for row in order[:5]]
            earlier = previous_ranks[(query["id"], method)].split()
            cutoff = {pid: round(float(s), 10) for pid, s in zip(ids, values)}
            rows.append({
                "query": query["id"],
                "query_text": query["query"],
                "method": method,
                "baseline_top5": " ".join(earlier),
                "expanded_top5": " ".join(top),
                "newly_indexed_in_top5": " ".join(pid for pid in top if pid in added_ids),
                "baseline_top5_words": sum(words[pid] for pid in earlier),
                "expanded_top5_words": sum(words[pid] for pid in top),
                "expanded_tied_at_cutoff": cutoff[top[-1]] == cutoff[order[5]["provision_id"]],
                "expanded_positive_scores": int(np.count_nonzero(np.asarray(values) > 1e-10)),
            })
    return rows


def main() -> None:
    docs = expanded_corpus()
    with PREVIOUS_RANKINGS_PATH.open(encoding="utf-8", newline="") as handle:
        previous_ranks = {
            (row["query"], row["method"]): row["top5"]
            for row in csv.DictReader(handle)
        }
    rankings = rank_expanded_corpus(docs, previous_ranks)
    with CORPUS_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        for doc in docs:
            handle.write(json.dumps(doc, ensure_ascii=False) + "\n")
    with RANKINGS_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rankings[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rankings)


if __name__ == "__main__":
    main()
