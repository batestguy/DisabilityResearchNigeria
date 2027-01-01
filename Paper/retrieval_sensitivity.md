# How often did search recover relevant provisions?

Exploratory results, 1 January 2027. One reader supplied the provisional relevance judgments. Each cell counts relevant provisions among the first five results. The four queries have 22 relevant query-provision pairs in total. The five-result limit permits at most 17 hits across these queries. The same provision may count for different queries.

| Search method | Access Q1 (8) | General support Q4 (3) | Individual support Q5 (4) | Physical access Q6 (7) | Hits |
|---|---:|---:|---:|---:|---:|
| BM25 keyword search | 5 | 1 | 3 | 3 | 12 |
| TF-IDF cosine | 5 | 1 | 2 | 3 | 11 |
| LSA, 8 components | 4 | 1 | 0 | 1 | 6 |
| LSA, 16 components | 5 | 1 | 0 | 0 | 6 |
| LSA, 32 components (original) | 4 | 1 | 0 | 2 | 7 |
| LSA, 64 components | 5 | 1 | 1 | 3 | 10 |

For individualized support, BM25 found Child's Rights Act section 16 and Disability Act sections 17 and 38. At 32 components, latent semantic analysis (LSA) missed all four reference provisions. At 64 it recovered section 17 alone. All six methods missed at least two of the three general-support references. Manual review remains necessary even where methods agree on the number of hits.

The first reader marked no statutory provision relevant for Q2, Q3 or Q7. Recall is undefined for each. The five results returned for each query are candidates for review. Q3 excludes the two 2026 exam timetables by design. The [exam instructions](pilot_comparison.md#exam-instructions-and-the-pupils-request) illustrate why the limits of the index matter.

This exploratory comparison uses the [original protocol](retrieval_baseline.md) and [all 42 rankings](../data/processed/retrieval_sensitivity.csv). No fifth-place tie crossed the cutoff. The small, related query set provides no independent test of a selected model. After independent coding and reconciliation, compare a fixed pretrained sentence encoder on the same corpus and report separately any new, unseen questions. Preserve long sections through documented chunking and return each provision at most once.
