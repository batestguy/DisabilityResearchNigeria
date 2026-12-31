"""Reproducible baseline retrieval benchmark comparing BM25 vs. TF-IDF/LSA.

Run command (from repository root):
    python scripts/retrieval_baseline.py

Inputs:
    - data/processed/federal_provisions.jsonl (domestic corpus: S03-S06, S12; excludes UN S01)

Outputs:
    - data/processed/retrieval_baseline_results.json

Methods (deterministic, zero external API calls, stdlib + numpy only):
    1. Okapi BM25 (k1=1.5, b=0.75) — lexical keyword baseline.
    2. TF-IDF + Truncated SVD / Latent Semantic Analysis (cosine similarity,
       k=min(32, n_docs-1)) — classical latent-vector baseline (NOT dense neural
       transformer embeddings).

Note on gold reference labels:
    The gold sets below reflect the PRELIMINARY single-reader draft in
    Paper/pilot_comparison.md (2026-12-30). Recall@5 is marked "undefined" when
    |gold| == 0, per Paper/codebook.md. Never infer absence of a legal right from
    search rankings alone.
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
JSONL_PATH = REPO_ROOT / "data" / "processed" / "federal_provisions.jsonl"
OUT_PATH = REPO_ROOT / "data" / "processed" / "retrieval_baseline_results.json"

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "have",
    "in", "is", "it", "may", "of", "on", "or", "shall", "that", "the", "to", "under",
    "was", "were", "with", "within", "such", "this", "any", "all",
}

# Pre-declared queries mapped to preliminary single-reader gold sets (domestic corpus S03-S06, S12).
# Q2 and Q3 have empty gold sets because NO operative reasonable-accommodation or exam-time
# provision was found in S03-S06 in the single-reader draft (S03:s.57 holds a stray definition
# fragment only, tracked explicitly as a false-positive trap).
QUERIES = [
    {
        "id": "Q1",
        "label": "Art. 24(2)(a)-(b): non-exclusion & free access",
        "query": "free inclusive primary secondary education without discrimination or segregation",
        "gold": ["S03:s.1", "S03:s.17", "S03:s.18", "S05:s.18", "S06:s.15", "S12:s.2", "S12:s.3", "S12:s.15"],
        "traps": [],
    },
    {
        "id": "Q2",
        "label": "Art. 24(2)(c): reasonable accommodation (general)",
        "query": "reasonable accommodation modification adjustment individual student requirements",
        "gold": [],
        "traps": ["S03:s.57", "S03:s.27"],
    },
    {
        "id": "Q3",
        "label": "Art. 24(2)(c): hypothetical extra exam time",
        "query": "extra examination time quiet room assessment adjustment disability student",
        "gold": [],
        "traps": ["S03:s.57", "S03:s.27"],
    },
    {
        "id": "Q4",
        "label": "Art. 24(2)(d): support in general education",
        "query": "trained teacher special facilities inclusive public school curriculum braille sign language",
        "gold": ["S03:s.18", "S03:s.19", "S04:r.155"],
        "traps": [],
    },
    {
        "id": "Q5",
        "label": "Art. 24(2)(e): individualized support measures",
        "query": "individualized education plan personalized assistive device support measure student",
        "gold": ["S03:s.17", "S03:s.20", "S03:s.38", "S06:s.16"],
        "traps": [],
    },
    {
        "id": "Q6",
        "label": "Art. 9: physical school accessibility & ramp",
        "query": "wheelchair ramp accessible toilet physical barrier school building",
        "gold": ["S03:s.3", "S03:s.4", "S03:s.6", "S03:s.8", "S04:r.155", "S04:r.168", "S04:r.169"],
        "traps": [],
    },
    {
        "id": "Q7",
        "label": "Lexical trap: accommodation for students",
        "query": "accommodation for students in schools",
        "gold": [],
        "traps": ["S03:s.27", "S03:s.57"],
    },
]


def tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-z]+", text.lower())
    return [t for t in tokens if len(t) > 1 and t not in STOPWORDS]


def load_domestic_corpus(jsonl_path: Path = JSONL_PATH) -> list[dict]:
    docs = []
    for line in jsonl_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec["source_id"] in {"S03", "S04", "S05", "S06", "S12"}:
            docs.append(rec)
    return docs


def rank_with_ties(ids: list[str], scores: list[float], top_k: int = 5) -> list[dict]:
    """Sort deterministically by (-score, id) and expose tie groups."""
    paired = sorted(zip(ids, scores), key=lambda x: (-round(float(x[1]), 10), x[0]))
    top = paired[:top_k]
    score_counts = Counter(round(float(s), 6) for _, s in top)
    rows = []
    prev_score = None
    rank = 0
    for idx, (pid, sc) in enumerate(top, start=1):
        rscore = round(float(sc), 6)
        if prev_score is None or rscore < prev_score:
            rank = idx
        prev_score = rscore
        rows.append(
            {
                "position": idx,
                "rank": rank,
                "tied": score_counts[rscore] > 1,
                "provision_id": pid,
                "score": rscore,
            }
        )
    return rows


def bm25_scores(query_tokens: list[str], doc_tokens: list[list[str]], k1: float = 1.5, b: float = 0.75) -> list[float]:
    n_docs = len(doc_tokens)
    if n_docs == 0:
        return []
    lengths = [len(dt) for dt in doc_tokens]
    avgdl = sum(lengths) / n_docs if n_docs else 1.0
    df: Counter[str] = Counter()
    tfs: list[Counter[str]] = []
    for dt in doc_tokens:
        c = Counter(dt)
        tfs.append(c)
        for term in c:
            df[term] += 1
    scores = []
    for tf, dl in zip(tfs, lengths):
        s = 0.0
        for q in query_tokens:
            f = tf.get(q, 0)
            if f == 0:
                continue
            idf = math.log(1.0 + (n_docs - df[q] + 0.5) / (df[q] + 0.5))
            denom = f + k1 * (1.0 - b + b * (dl / avgdl))
            s += idf * (f * (k1 + 1.0)) / denom
        scores.append(s)
    return scores


def build_lsa_index(doc_tokens: list[list[str]], n_components: int = 32) -> tuple[dict[str, int], np.ndarray, np.ndarray, np.ndarray]:
    vocab = sorted({t for dt in doc_tokens for t in dt})
    vidx = {t: i for i, t in enumerate(vocab)}
    n_docs = len(doc_tokens)
    n_terms = len(vocab)
    mat = np.zeros((n_docs, n_terms), dtype=np.float64)
    df = np.zeros(n_terms, dtype=np.float64)
    for d_i, dt in enumerate(doc_tokens):
        c = Counter(dt)
        total = max(sum(c.values()), 1)
        for term, cnt in c.items():
            t_i = vidx[term]
            mat[d_i, t_i] = cnt / total
            df[t_i] += 1.0
    idf = np.log((1.0 + n_docs) / (1.0 + df)) + 1.0
    tfidf = mat * idf
    # Deterministic SVD (numpy.linalg.svd)
    u, s, vt = np.linalg.svd(tfidf, full_matrices=False)
    k = min(n_components, len(s), max(1, n_docs - 1))
    doc_vecs = u[:, :k] * s[:k]
    norms = np.linalg.norm(doc_vecs, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    doc_vecs = doc_vecs / norms
    proj = vt[:k, :]  # (k, n_terms)
    return vidx, idf, proj, doc_vecs


def lsa_scores(query_tokens: list[str], vidx: dict[str, int], idf: np.ndarray, proj: np.ndarray, doc_vecs: np.ndarray) -> list[float]:
    q_vec = np.zeros(len(vidx), dtype=np.float64)
    c = Counter(t for t in query_tokens if t in vidx)
    total = max(sum(c.values()), 1)
    for term, cnt in c.items():
        q_vec[vidx[term]] = (cnt / total) * idf[vidx[term]]
    q_lat = proj @ q_vec
    q_norm = np.linalg.norm(q_lat)
    if q_norm == 0:
        return [0.0] * len(doc_vecs)
    q_lat = q_lat / q_norm
    return (doc_vecs @ q_lat).tolist()


def evaluate_topk(top_rows: list[dict], gold: list[str], traps: list[str]) -> dict:
    gold_set = set(gold)
    trap_set = set(traps)
    retrieved = [r["provision_id"] for r in top_rows]
    hits = sum(1 for pid in retrieved if pid in gold_set)
    trap_hits = [pid for pid in retrieved if pid in trap_set]
    recall: float | str = "undefined" if len(gold_set) == 0 else round(hits / len(gold_set), 4)
    precision = round(hits / len(retrieved), 4) if retrieved else 0.0
    return {
        "gold_count": len(gold_set),
        "hits_at_5": hits,
        "recall_at_5": recall,
        "precision_at_5": precision,
        "trap_hits_at_5": trap_hits,
    }


def run_benchmark(docs: list[dict] | None = None) -> dict:
    if docs is None:
        docs = load_domestic_corpus()
    ids = [d["provision_id"] for d in docs]
    doc_tokens = [tokenize(f"{d['heading']} {d['text']}") for d in docs]
    vidx, idf, proj, doc_vecs = build_lsa_index(doc_tokens, n_components=32)

    results = []
    for q in QUERIES:
        qt = tokenize(q["query"])
        bm_top = rank_with_ties(ids, bm25_scores(qt, doc_tokens), top_k=5)
        lsa_top = rank_with_ties(ids, lsa_scores(qt, vidx, idf, proj, doc_vecs), top_k=5)
        results.append(
            {
                "id": q["id"],
                "label": q["label"],
                "query": q["query"],
                "gold": q["gold"],
                "traps": q["traps"],
                "bm25": {"top5": bm_top, "metrics": evaluate_topk(bm_top, q["gold"], q["traps"])},
                "tfidf_lsa": {"top5": lsa_top, "metrics": evaluate_topk(lsa_top, q["gold"], q["traps"])},
            }
        )
    return {
        "corpus_size": len(docs),
        "sources_included": sorted({d["source_id"] for d in docs}),
        "lsa_components": int(proj.shape[0]),
        "gold_status": "preliminary_single_reader",
        "queries": results,
    }


def main() -> None:
    payload = run_benchmark()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} | corpus={payload['corpus_size']} docs | LSA k={payload['lsa_components']}")
    for q in payload["queries"]:
        bm = q["bm25"]["metrics"]
        ls = q["tfidf_lsa"]["metrics"]
        print(
            f"  {q['id']} | BM25 hits={bm['hits_at_5']}/{bm['gold_count']} R@5={bm['recall_at_5']} traps={bm['trap_hits_at_5']} "
            f"| LSA hits={ls['hits_at_5']}/{ls['gold_count']} R@5={ls['recall_at_5']} traps={ls['trap_hits_at_5']}"
        )


if __name__ == "__main__":
    main()
