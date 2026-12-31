# Phase 5 retrieval baseline: BM25 vs. TF-IDF/LSA

Updated: `2026-12-31` · Companion to [Pilot comparison](pilot_comparison.md) and [Draft coding guide](codebook.md).

> **Preliminary single-reader baseline — do not cite as final performance.**  
> Gold reference sets reflect `gold_status: "preliminary_single_reader"` updated on `2026-12-31` after adding the *Compulsory, Free Universal Basic Education Act, 2004* (`S12`, 6 extracted sections). Independent second-reader double-coding and remaining examination-body rulebooks (WAEC, JAMB, and NECO SSCE / exam-day conduct manuals) remain required before publishing final benchmark claims.

## Reproducibility and artifacts

- **Extraction command:** `python scripts/extract_provisions.py` → `data/processed/federal_provisions.jsonl` and `data/processed/federal_provisions_summary.csv` (**89** total rows).
- **Benchmark command:** `python scripts/retrieval_baseline.py` → `data/processed/retrieval_baseline_results.json`.
- **Unit tests:** `python -m unittest discover -s tests -v`.

## Corpus and method specification

- **Indexed domestic corpus (80 provisions):**
  - `S03` — *Discrimination Against Persons with Disabilities (Prohibition) Act, 2018*: 58 sections (`s. 1`–`s. 58`).
  - `S04` — *Persons with Disabilities (Accessibility) Regulations, 2023* (S.I. No. 51): 8 extracted provisions (`Reg. 1`, `Reg. 2`, `Reg. 155`, `Reg. 168`–`Reg. 172`).
  - `S05` — *Constitution of the Federal Republic of Nigeria, 1999* (updated 2023): 5 extracted provisions (`s. 6(6)(c)`, `s. 12`, `s. 18`, `s. 42`, `s. 46`).
  - `S06` — *Child’s Rights Act, 2003*: 3 extracted provisions (`s. 10`, `s. 15`, `s. 16`).
  - `S12` — *Compulsory, Free Universal Basic Education Act, 2004*: 6 extracted provisions (`s. 1`, `s. 2`, `s. 3`, `s. 4`, `s. 6`, `s. 15`).
- **Excluded from search index:** `S01` (9 UN CRPD treaty entries) is excluded so international treaty text cannot leak into domestic statutory retrieval. Administrative circular `S13` (*NECO 2026 BECE Registration Guidelines*) is logged separately and not indexed inside the statutory corpus.
- **Baselines (deterministic, local, zero external API calls):**
  1. **Okapi BM25** (`k1 = 1.5`, `b = 0.75`) — lexical keyword baseline over concatenated heading and provision text.
  2. **TF-IDF + Truncated SVD / Latent Semantic Analysis (LSA)** (`k = 32` components, cosine similarity) — classical latent-vector baseline. *Important distinction:* this is **not** a dense neural transformer embedding model.
- **Evaluation rules (per [codebook.md](codebook.md)):** Top-5 reading budget (`@5`), ties preserved deterministically by `(-round(score, 10), provision_id)`, raw counts reported alongside `Recall@5` and `Precision@5`, and `Recall@5 = "undefined"` whenever the gold set is empty (`|gold| = 0`). Search rankings are never used to establish absence of a legal right.

## Summary results (`Q1`–`Q7`)

All figures below come directly from `data/processed/retrieval_baseline_results.json`.

| Query ID | Duty / test & query string | Gold count | BM25 Hits@5 | BM25 Recall@5 | BM25 Precision@5 | BM25 Traps@5 | TF-IDF/LSA Hits@5 | TF-IDF/LSA Recall@5 | TF-IDF/LSA Precision@5 | TF-IDF/LSA Traps@5 |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| `Q1` | **Art. 24(2)(a)–(b):** `"free inclusive primary secondary education without discrimination or segregation"` | 8 | 5/8 | 0.625 | 1.0 | None | 4/8 | 0.5 | 0.8 | None |
| `Q2` | **Art. 24(2)(c) (general):** `"reasonable accommodation modification adjustment individual student requirements"` | 0 | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1), `S03:s.57` (#2) | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1) |
| `Q3` | **Art. 24(2)(c) (extra exam time):** `"extra examination time quiet room assessment adjustment disability student"` | 0 | 0/0 | `undefined` | 0.0 | `S03:s.57` (#5) | 0/0 | `undefined` | 0.0 | None |
| `Q4` | **Art. 24(2)(d):** `"trained teacher special facilities inclusive public school curriculum braille sign language"` | 3 | 1/3 | 0.3333 | 0.2 | None | 1/3 | 0.3333 | 0.2 | None |
| `Q5` | **Art. 24(2)(e):** `"individualized education plan personalized assistive device support measure student"` | 4 | 3/4 | 0.75 | 0.6 | None | 0/4 | 0.0 | 0.0 | None |
| `Q6` | **Art. 9 (school ramp / access):** `"wheelchair ramp accessible toilet physical barrier school building"` | 7 | 3/7 | 0.4286 | 0.6 | None | 2/7 | 0.2857 | 0.4 | None |
| `Q7` | **Lexical trap:** `"accommodation for students in schools"` | 0 | 0/0 | `undefined` | 0.0 | `S03:s.27` (#1), `S03:s.57` (#4) | 0/0 | `undefined` | 0.0 | `S03:s.27` (#2) |

## Failure modes and lexical traps

1. **Housing trap (`S03:s.27`):** BM25 places `S03:s.27` (housing/hostel priority) at **rank #1** for both `Q2` and `Q7`; TF-IDF/LSA places `S03:s.27` at **#1** for `Q2` and **#2** for `Q7` (behind `S04:r.155`). Word overlap on `"accommodation"` misleads both lexical and classical latent-vector scoring.
2. **Stray definition trap (`S03:s.57`):** BM25 surfaces `S03:s.57` (interpretation section, containing `"reasonable accommodation"` only inside `"undue hardship"` para. (b)) in the top 5 for `Q2` (#2), `Q3` (#5), and `Q7` (#4). A reader relying on search hits without reading the operative clause could mistake a definition fragment for an enforceable duty.
3. **False-positive hits on absent exam-time query (`Q3`):** Both methods rank `S04:r.170` (issuance of guidelines) at #1 and include `S03:s.22` (Certificate of Disability) in the top 5 (`#4` in BM25, `#2` in TF-IDF/LSA). BM25 also returns `S12:s.4` (parental duty) at `#2`.
4. **Effect of adding `S12` (corpus 74 → 80 documents):**
   - `Q1` (gold expanded 5 → 8): BM25 reaches **1.0 precision** (`5/5` hits: `S03:s.17`, `S03:s.18`, `S12:s.2`, `S12:s.3`, `S05:s.18`), missing `S03:s.1`, `S06:s.15`, and `S12:s.15` only because the reading budget is capped at 5. TF-IDF/LSA finds `4/8` (`S03:s.17`, `S05:s.18`, `S12:s.15`, `S12:s.2`) alongside `S03:s.21` (free healthcare, `#4`).
   - `Q5` (gold=4): Adding `S12` pushes **TF-IDF/LSA down from `1/4` to `0/4`** (`S12:s.15` and `S12:s.2` displace `S03:s.17` from the top 5), while BM25 holds steady at `3/4` (`S06:s.16`, `S03:s.17`, `S03:s.38`, missing `S03:s.20`).
   - `Q6` (gold=7): BM25 improves from `2/7` to `3/7` (`S03:s.4`, `S03:s.8`, `S03:s.3`), still missing `S03:s.6` and `S04:r.155`/`r.168`/`r.169`. TF-IDF/LSA stays at `2/7` (`S03:s.4`, `S03:s.8`).
5. **Why TF-IDF/LSA collapsed on `Q5`:** On a small, sparse corpus of 80 legal sections with short provisions (e.g., `S03:s.19` = 72 chars, `S04:r.155` = 96 chars), truncating TF-IDF to 32 latent dimensions smears rare exact terms (such as `"assistive"` and `"device"`) across longer general-education definitions (`S12:s.15`, `S06:s.15`, `S12:s.2`).

## Limitations and next steps

- **Single-reader gold sets:** All `gold` and `traps` labels are provisional. Freeze the final reference sets only after independent second-reader double-coding and disagreement resolution.
- **No dense neural embeddings yet:** This baseline tests BM25 and classical TF-IDF/LSA only. Add a local, open-weight dense embedding comparator (zero paid API) once the gold set is frozen.
- **Remaining corpus items:** Re-run `scripts/retrieval_baseline.py` if any additional binding rules or verified OCR text of `S03` are added.
- **Small query count:** With 7 queries (only 4 with non-empty gold sets), report raw counts and concrete failure examples rather than statistical significance or broad generalization claims.
