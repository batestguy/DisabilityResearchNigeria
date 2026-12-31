# Phase 5 retrieval baseline: BM25 vs. TF-IDF/LSA

Updated: `2026-12-31` · Companion to [Pilot comparison](pilot_comparison.md) and [Draft coding guide](codebook.md).

> **Preliminary single-reader baseline — do not cite as final performance.**  
> Gold reference sets reflect `gold_status: "preliminary_single_reader"` from the `2026-12-30` single-reader draft in [pilot_comparison.md](pilot_comparison.md). Independent second-reader double-coding and missing federal texts (*UBE Act 2004*, WAEC/NECO/JAMB official exam rulebooks) remain required before publishing final benchmark claims.

## Reproducibility and artifacts

- **Extraction command:** `python scripts/extract_provisions.py` → `data/processed/federal_provisions.jsonl` and `data/processed/federal_provisions_summary.csv` (83 total rows).
- **Benchmark command:** `python scripts/retrieval_baseline.py` → `data/processed/retrieval_baseline_results.json`.
- **Unit tests:** `python -m unittest discover -s tests -v`.

## Corpus and method specification

- **Indexed domestic corpus (74 provisions):**
  - `S03` — *Discrimination Against Persons with Disabilities (Prohibition) Act, 2018*: 58 sections (`s. 1`–`s. 58`).
  - `S04` — *Persons with Disabilities (Accessibility) Regulations, 2023* (S.I. No. 51): 8 extracted provisions (`Reg. 1`, `Reg. 2`, `Reg. 155`, `Reg. 168`–`Reg. 172`).
  - `S05` — *Constitution of the Federal Republic of Nigeria, 1999* (updated 2023): 5 extracted provisions (`s. 6(6)(c)`, `s. 12`, `s. 18`, `s. 42`, `s. 46`).
  - `S06` — *Child’s Rights Act, 2003*: 3 extracted provisions (`s. 10`, `s. 15`, `s. 16`).
- **Excluded from search index:** `S01` (9 UN CRPD treaty entries) is excluded so international treaty text cannot leak into domestic statutory retrieval.
- **Baselines (deterministic, local, zero external API calls):**
  1. **Okapi BM25** (`k1 = 1.5`, `b = 0.75`) — lexical keyword baseline over concatenated heading and provision text.
  2. **TF-IDF + Truncated SVD / Latent Semantic Analysis (LSA)** (`k = 32` components, cosine similarity) — classical latent-vector baseline. *Important distinction:* this is **not** a dense neural transformer embedding model.
- **Evaluation rules (per [codebook.md](codebook.md)):** Top-5 reading budget (`@5`), ties preserved deterministically by `(-round(score, 10), provision_id)`, raw counts reported alongside `Recall@5` and `Precision@5`, and `Recall@5 = "undefined"` whenever the gold set is empty (`|gold| = 0`). Search rankings are never used to establish absence of a legal right.

## Summary results (`Q1`–`Q7`)

All figures below come directly from `data/processed/retrieval_baseline_results.json`.

| Query ID | Duty / test & query string | Gold count | BM25 Hits@5 | BM25 Recall@5 | BM25 Precision@5 | BM25 Traps@5 | TF-IDF/LSA Hits@5 | TF-IDF/LSA Recall@5 | TF-IDF/LSA Precision@5 | TF-IDF/LSA Traps@5 |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| `Q1` | **Art. 24(2)(a)–(b):** `"free inclusive primary secondary education without discrimination or segregation"` | 5 | 4/5 | 0.8 | 0.8 | None | 4/5 | 0.8 | 0.8 | None |
| `Q2` | **Art. 24(2)(c) (general):** `"reasonable accommodation modification adjustment individual student requirements"` | 0 | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1), `S03:s.57` (#2) | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1) |
| `Q3` | **Art. 24(2)(c) (extra exam time):** `"extra examination time quiet room assessment adjustment disability student"` | 0 | 0/0 | `undefined` | 0.0 | `S03:s.57` (#5) | 0/0 | `undefined` | 0.0 | None |
| `Q4` | **Art. 24(2)(d):** `"trained teacher special facilities inclusive public school curriculum braille sign language"` | 3 | 1/3 | 0.3333 | 0.2 | None | 1/3 | 0.3333 | 0.2 | None |
| `Q5` | **Art. 24(2)(e):** `"individualized education plan personalized assistive device support measure student"` | 4 | 3/4 | 0.75 | 0.6 | None | 1/4 | 0.25 | 0.2 | None |
| `Q6` | **Art. 9 (school ramp / access):** `"wheelchair ramp accessible toilet physical barrier school building"` | 7 | 2/7 | 0.2857 | 0.4 | None | 2/7 | 0.2857 | 0.4 | None |
| `Q7` | **Lexical trap:** `"accommodation for students in schools"` | 0 | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1), `S03:s.57` (#4) | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1) |

## Failure modes and lexical traps

1. **Housing trap (`S03:s.27`):** Both BM25 and TF-IDF/LSA place `S03:s.27` (housing/hostel priority) at **rank #1** for both `Q2` (`reasonable accommodation ...`) and `Q7` (`accommodation for students in schools`). Word overlap on `"accommodation"` misleads both lexical and classical latent-vector scoring.
2. **Stray definition trap (`S03:s.57`):** BM25 surfaces `S03:s.57` (interpretation section, containing `"reasonable accommodation"` only inside `"undue hardship"` para. (b)) in the top 5 for `Q2` (#2), `Q3` (#5), and `Q7` (#4). A reader relying on search hits without reading the operative clause could mistake a definition fragment for an enforceable duty.
3. **False-positive hits on absent exam-time query (`Q3`):** Both methods rank `S04:r.170` (issuance of guidelines) at #1 and include `S03:s.22` (Certificate of Disability) in the top 5 (`#3` in BM25, `#2` in TF-IDF/LSA) when no operative exam-time rule exists in the indexed domestic statutes.
4. **Missed provisions and cross-instrument remedies:**
   - `Q1`: Both methods find `S03:s.17`, `S03:s.18`, `S05:s.18`, and `S06:s.15`, **miss** the general non-discrimination anchor `S03:s.1`, and surface `S03:s.21` (free healthcare) in the top 5 (`#5` in BM25, `#3` in TF-IDF/LSA).
   - `Q4`: Both find `S03:s.18` (#1) but **miss** `S03:s.19` (subsidized special-education personnel training) and `S04:r.155` (school built-environment compliance).
   - `Q5`: BM25 finds 3 of 4 (`S03:s.17`, `S06:s.16`, `S03:s.38`), missing `S03:s.20` (communication mode); TF-IDF/LSA drops to 1 of 4 (`S03:s.17` only).
   - `Q6`: Both find `S03:s.4` and `S03:s.8` but **miss** `S03:s.3`, `S03:s.6`, and the cross-instrument regulations `S04:r.155`, `S04:r.168`, and `S04:r.169` (administrative fines and seal-off powers).
5. **Why TF-IDF/LSA underperformed BM25 on `Q5`:** On a small, sparse corpus of 74 legal sections with short provisions (some under 100 characters, e.g., `S03:s.19` = 72 chars, `S04:r.155` = 96 chars), truncating TF-IDF to 32 latent dimensions smears rare exact legal terms (such as `"assistive"` and `"device"`) across unrelated documents sharing generic words (`"shall"`, `"person"`, `"education"`).

## Limitations and next steps

- **Single-reader gold sets:** All `gold` and `traps` labels are provisional. Freeze the final reference sets only after independent second-reader double-coding and disagreement resolution.
- **No dense neural embeddings yet:** This baseline tests BM25 and classical TF-IDF/LSA only. Add a local, open-weight dense embedding comparator (zero paid API) once the gold set is frozen.
- **Incomplete statutory corpus:** Re-run `scripts/retrieval_baseline.py` after primary PDFs for the *UBE Act 2004*, WAEC/NECO/JAMB official exam rulebooks, and any verified OCR text of `S03` are integrated.
- **Small query count:** With 7 queries (only 4 with non-empty gold sets), report raw counts and concrete failure examples rather than statistical significance or broad generalization claims.
