# Scripts and reproducible run guide

Updated: `2026-12-31` · Run all commands from the `DisabilityResearchNigeria/` repository root using Python 3.13 (`numpy`, `pandas`, `pymupdf`/`fitz`, `beautifulsoup4`; zero paid APIs or external calls at run time).

## Commands

| Script | Run command | Inputs | Outputs |
|---|---|---|---|
| `extract_provisions.py` | `python scripts/extract_provisions.py` | Local raw documents under git-ignored `data/raw/` (`S01`, `S03`–`S06`, `S12`; optional `S10` if OCR'd) | `data/processed/federal_provisions.jsonl`, `data/processed/federal_provisions_summary.csv` |
| `retrieval_baseline.py` | `python scripts/retrieval_baseline.py` | `data/processed/federal_provisions.jsonl` (domestic `S03`–`S06`, `S12`; excludes UN treaty text `S01`) | `data/processed/retrieval_baseline_results.json` |
| `build_state_feasibility.py` | `python scripts/build_state_feasibility.py` *(or pass `--curbcut-public-dir <path>`)* | **Public-only** tables under the supplied public directory (refuses any path containing `restricted`) | `data/processed/state_feasibility.csv` |

## Tests

```powershell
python -m unittest discover -s tests -v
```

- `tests/test_extract_provisions.py` checks synthetic section-number parsing, unique IDs, all 58 Disability Act sections, required article/section numbers across `S01`/`S03`–`S06`, and key verbatim phrases.
- `tests/test_retrieval_baseline.py` checks deterministic rankings, tie preservation, `undefined` recall on empty gold sets, and exact agreement with `data/processed/retrieval_baseline_results.json`.
- `tests/test_build_state_feasibility.py` checks the public-only directory guard (refusing `restricted` and missing paths), the 37-row/17-column CSV schema, zero empty fields, geopolitical zone coverage, precision-flag counts, and secondary domestication counts.

## Data-governance boundary

Use only approved public tables. Keep all restricted data outside this repository and its analysis workflow.

## Pilot sensitivity and independent review

From the repository root run Python 3.14.4 with NumPy 2.4.6 and scikit-learn 1.9.0 as used on 1 January 2027. Both scripts use the existing federal JSONL and query definitions. No random sampling or network calls.

- python scripts/retrieval_sensitivity.py writes data/processed/retrieval_sensitivity.csv. See [results](../Paper/retrieval_sensitivity.md).
- python scripts/build_reader_pack.py regenerates blank templates under Paper/reader_pack. Copy templates elsewhere before scoring. Regeneration overwrites those three CSV files.
- python -m unittest discover -s tests checks the saved baseline rankings and reader templates alongside existing tests.

## Revised review materials

Run python -B scripts/build_coverage_v2.py first and then python -B scripts/build_review_v2.py. The latter regenerates five blank CSV templates in Paper/reader_v2 using the expanded search collection. Save completed reviews separately. See [coverage](../Paper/coverage_v2.md) and [current reader instructions](../Paper/reader_v2/README.md). The earlier generator is for the original pilot only.
