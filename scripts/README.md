# Scripts and reproducible run guide

Updated: `2026-12-31` · Run all commands from the `DisabilityResearchNigeria/` repository root using Python 3.13 (`numpy`, `pandas`, `pymupdf`/`fitz`, `beautifulsoup4`; zero paid APIs or external calls at run time).

## Commands

| Script | Run command | Inputs | Outputs |
|---|---|---|---|
| `extract_provisions.py` | `python scripts/extract_provisions.py` | Local raw documents under git-ignored `data/raw/` (`S01`, `S03`–`S06`, `S12`; optional `S10` if OCR'd) | `data/processed/federal_provisions.jsonl`, `data/processed/federal_provisions_summary.csv` |
| `retrieval_baseline.py` | `python scripts/retrieval_baseline.py` | `data/processed/federal_provisions.jsonl` (domestic `S03`–`S06`, `S12`; excludes UN treaty text `S01`) | `data/processed/retrieval_baseline_results.json` |
| `build_state_feasibility.py` | `python scripts/build_state_feasibility.py` *(or pass `--curbcut-public-dir <path>`)* | **Public-only** tables under `D:\Curb Cut Disability\data\public\` (refuses any path containing `restricted`) | `data/processed/state_feasibility.csv` |

## Tests

```powershell
python -m unittest discover -s tests -v
```

- `tests/test_extract_provisions.py` checks synthetic section-number parsing, unique IDs, all 58 Disability Act sections, required article/section numbers across `S01`/`S03`–`S06`, and key verbatim phrases.
- `tests/test_retrieval_baseline.py` checks deterministic rankings, tie preservation, `undefined` recall on empty gold sets, and exact agreement with `data/processed/retrieval_baseline_results.json`.
- `tests/test_build_state_feasibility.py` checks the public-only directory guard (refusing `restricted` and missing paths), the 37-row/17-column CSV schema, zero empty fields, geopolitical zone coverage, precision-flag counts, and secondary domestication counts.

## Data-governance boundary

Never point `build_state_feasibility.py` or any script in this repository at `D:\Curb Cut Disability\data\restricted\`. Licensed microdata stay strictly local to the Curb Cut project.
