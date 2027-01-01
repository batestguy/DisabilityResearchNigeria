"""Exploratory sensitivity analysis. Fit only on the domestic index."""
import csv
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

import retrieval_baseline as base


def compare(docs):
    ids = [d["provision_id"] for d in docs]
    if len(set(ids)) != len(ids) or len(ids) <= 64:
        raise ValueError("Expected distinct provisions and enough rows for 64 components")
    tokens = [base.tokenize(d["heading"] + " " + d["text"]) for d in docs]
    vectorizer = TfidfVectorizer(analyzer=list)
    matrix = vectorizer.fit_transform(tokens)
    indexes = {k: base.build_lsa_index(tokens, k) for k in (8, 16, 32, 64)}
    for q in base.QUERIES:
        qt = base.tokenize(q["query"])
        scores = {"BM25": base.bm25_scores(qt, tokens),
                  "TF-IDF": (matrix @ vectorizer.transform([qt]).T).toarray().ravel()}
        for k, index in indexes.items():
            scores[f"LSA-{k}"] = base.lsa_scores(qt, *index)
        for method, values in scores.items():
            order = base.rank_with_ties(ids, values, 6)
            top = order[:5]
            metrics = base.evaluate_topk(top, q["gold"], q["traps"])
            cutoff = {pid: round(float(s), 10) for pid, s in zip(ids, values)}
            yield dict(query=q["id"], method=method, **metrics,
                       tied_at_cutoff=cutoff[order[4]["provision_id"]] == cutoff[order[5]["provision_id"]],
                       positive_scores=int(np.count_nonzero(np.asarray(values) > 1e-10)),
                       top5=" ".join(r["provision_id"] for r in top))


if __name__ == "__main__":
    rows = list(compare(base.load_domestic_corpus()))
    path = base.JSONL_PATH.with_name("retrieval_sensitivity.csv")
    with path.open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
