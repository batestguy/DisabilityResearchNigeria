# State feasibility table (36 states + FCT)

Updated: `2026-12-31` · Companion to [Doctoral research plan](README.md) and [Source register](../Paper/source_register.md).

> **Provisional feasibility overview — no states selected yet.**  
> Legal domestication status and cited enactment years come from secondary 2026 civil-society trackers and **must** be verified against primary state gazettes before final case selection. Survey disability estimates reflect small state subsamples in several jurisdictions; read confidence intervals and precision flags before comparing states.

## Data sources and governance boundary

- **Build command:** `python scripts/build_state_feasibility.py` → `data/processed/state_feasibility.csv` (37 rows, 17 columns, zero empty cells).
- **Unit tests:** `tests/test_build_state_feasibility.py` checks the public-only directory guard, schema, completeness, zone coverage, precision flags, and secondary domestication counts.
- **Public-only inputs (no restricted microdata used):**
  1. Child ages 5–17 disability estimates (`disability3`, all sexes): public Curb Cut aggregate table (`dhs2024_state.csv`, derived from NDHS 2024).
  2. Adults ages 15+ reporting `"a lot of difficulty"` or `"cannot do at all"`: published NDHS 2024 Final Report (`FR395`, Tables 14.2.1 and 14.2.2; women/men already reported as percentages).
  3. State context covariates: multidimensional poverty headcount (`MPI 2022`), female literacy (`2021`), urban share (`2020`), and projected population (`2023`) from public state covariates (`state_covariates.csv`).
  4. Secondary 2026 domestication tracker list and notable pre-/post-2019 law-year notes embedded in `scripts/build_state_feasibility.py`.
- **Governance boundary:** `build_state_feasibility.py` explicitly refuses any input path containing `restricted`. Licensed household microdata stay strictly outside this repository.

## Key patterns and measurement cautions

- **Secondary domestication split (37 jurisdictions):**
  - **26 domesticated** per secondary 2026 tracker:
    - **7 with pre-2019 cited years** (*must verify gazette*): Anambra (2018), Bauchi (2010/2013), Kano (2018, amended 2020), Kwara (2016), Lagos (2010/2011), Oyo (2017, amended 2022), Plateau (2005).
    - **5 with post-2019 cited years** (*must verify gazette*): Ekiti (2020), Enugu (2023), Kaduna (2021), Kogi (2019), Osun (2024).
    - **14 requiring enactment-year verification:** Abia, Adamawa, Benue, Cross River, Edo, Federal Capital Territory, Gombe, Imo, Jigawa, Nasarawa, Niger, Ondo, Sokoto, Zamfara.
  - **11 not yet domesticated** per secondary 2026 tracker: Akwa Ibom, Bayelsa, Borno, Delta, Ebonyi, Katsina, Kebbi, Ogun, Rivers, Taraba, Yobe.
- **Child 5–17 disability precision flags:** **14 `reliable`** and **23 `review`** (wide confidence intervals or smaller effective samples).
- **Reporting and measurement warning:** Extreme state point estimates — such as **Imo** (`9.95% [8.02–12.16%]`, `reliable`) compared with **Lagos** (`0.11% [0.01–0.50%]`, `review`) and **Zamfara** (`0.06% [0.00–0.38%]`, `review`) — should be treated as signals to investigate stigma, screening practices, urban/rural sampling, and survey precision rather than simple rankings of true underlying disability prevalence.
- **Units note:** In `data/processed/state_feasibility.csv`, child disability, MPI 2022, female literacy 2021, and urban share 2020 are stored as proportions (`0–1`) and displayed below as percentages (`× 100`). Adult NDHS 2024 women/men columns are already stored as percentages.

## Complete 37-jurisdiction table

| State | Zone | Child 5–17 est. [95% CI] | Flag | Women / Men 15+ (a lot+) | MPI 2022 | Female literacy 2021 | Urban share 2020 | Pop. 2023 | Secondary status | Law-year note (unverified) |
|---|---|---|---|---|---|---|---|---:|---|---|
| Abia | South East | 0.82% [0.32–1.71%] | review | 10.3% / 9.1% | 29.8% | 64.2% | 94.9% | 4,232,255 | Domesticated | Verify enactment year in state gazette |
| Adamawa | North East | 0.47% [0.15–1.12%] | reliable | 3.8% / 4.0% | 68.7% | 33.3% | 68.4% | 5,017,720 | Domesticated | Verify enactment year in state gazette |
| Akwa Ibom | South South | 0.15% [0.01–0.62%] | review | 2.9% / 2.8% | 71.3% | 60.8% | 95.8% | 5,044,286 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Anambra | South East | 0.18% [0.03–0.57%] | review | 1.6% / 2.0% | 32.1% | 78.7% | 97.8% | 6,061,011 | Domesticated | Pre-2019 (2018 cited; verify gazette) |
| Bauchi | North East | 1.22% [0.16–4.22%] | reliable | 1.2% / 3.5% | 73.9% | 10.9% | 55.7% | 8,529,872 | Domesticated | Pre-2019 (2010/2013 cited; verify gazette) |
| Bayelsa | South South | 0.45% [0.10–1.24%] | review | 2.4% / 1.2% | 88.5% | 46.6% | 89.3% | 2,583,352 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Benue | North Central | 1.28% [0.56–2.48%] | reliable | 6.3% / 5.4% | 75.0% | 40.0% | 61.4% | 6,259,867 | Domesticated | Verify enactment year in state gazette |
| Borno | North East | 0.25% [0.06–0.66%] | review | 1.1% / 2.3% | 72.5% | 23.8% | 67.3% | 6,207,654 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Cross River | South South | 1.17% [0.59–2.07%] | reliable | 1.9% / 2.2% | 75.4% | 41.3% | 80.9% | 4,490,963 | Domesticated | Verify enactment year in state gazette |
| Delta | South South | 0.79% [0.36–1.49%] | review | 3.0% / 3.3% | 47.6% | 55.5% | 90.6% | 5,737,314 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Ebonyi | South East | 0.21% [0.05–0.57%] | review | 3.4% / 3.9% | 78.0% | 73.4% | 85.8% | 3,315,180 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Edo | South South | 0.49% [0.16–1.14%] | review | 1.4% / 1.1% | 35.4% | 57.8% | 88.5% | 4,874,613 | Domesticated | Verify enactment year in state gazette |
| Ekiti | South West | 0.17% [0.00–1.00%] | review | 3.0% / 2.5% | 36.0% | 49.2% | 94.9% | 3,667,047 | Domesticated | Post-2019 (2020 cited; verify gazette) |
| Enugu | South East | 0.77% [0.30–1.60%] | review | 3.9% / 5.2% | 63.1% | 67.3% | 92.5% | 4,768,489 | Domesticated | Post-2019 (2023 cited; verify gazette) |
| Federal Capital Territory | North Central | 1.16% [0.47–2.37%] | reliable | 1.9% / 2.2% | 48.3% | 52.6% | 89.2% | 3,171,148 | Domesticated | Verify enactment year in state gazette |
| Gombe | North East | 0.47% [0.21–0.89%] | reliable | 2.0% / 2.4% | 86.2% | 28.1% | 73.5% | 4,058,199 | Domesticated | Verify enactment year in state gazette |
| Imo | South East | 9.95% [8.02–12.16%] | reliable | 6.4% / 5.0% | 40.7% | 83.5% | 97.4% | 5,548,808 | Domesticated | Verify enactment year in state gazette |
| Jigawa | North West | 0.80% [0.48–1.25%] | reliable | 1.3% / 2.3% | 84.3% | 6.7% | 56.8% | 7,687,056 | Domesticated | Verify enactment year in state gazette |
| Kaduna | North West | 0.61% [0.34–1.03%] | reliable | 2.2% / 3.3% | 73.9% | 39.2% | 70.7% | 9,249,537 | Domesticated | Post-2019 (2021 cited; verify gazette) |
| Kano | North West | 2.78% [1.94–3.84%] | reliable | 3.7% / 4.5% | 66.3% | 40.2% | 87.3% | 15,671,491 | Domesticated | Pre-2019 (2018, amended 2020 cited; verify gazette) |
| Katsina | North West | 0.42% [0.16–0.89%] | reliable | 1.6% / 3.6% | 72.7% | 19.1% | 67.7% | 10,661,373 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Kebbi | North West | 0.24% [0.08–0.53%] | review | 1.3% / 3.2% | 82.2% | 8.9% | 62.3% | 5,711,801 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Kogi | North Central | 0.45% [0.08–1.42%] | review | 5.4% / 3.7% | 61.3% | 37.2% | 81.0% | 4,557,686 | Domesticated | Post-2019 (2019 cited; verify gazette) |
| Kwara | North Central | 0.46% [0.19–0.95%] | review | 0.6% / 1.7% | 48.3% | 34.6% | 77.2% | 3,626,882 | Domesticated | Pre-2019 (2016 cited; verify gazette) |
| Lagos | South West | 0.11% [0.01–0.50%] | review | 0.7% / 0.7% | 29.4% | 71.7% | 99.2% | 13,710,862 | Domesticated | Pre-2019 (2010/2011 cited; verify gazette) |
| Nasarawa | North Central | 0.44% [0.13–1.09%] | review | 1.0% / 1.0% | 60.7% | 23.4% | 67.1% | 2,948,849 | Domesticated | Verify enactment year in state gazette |
| Niger | North Central | 0.16% [0.03–0.47%] | review | 1.0% / 1.4% | 69.1% | 23.0% | 58.6% | 6,965,970 | Domesticated | Verify enactment year in state gazette |
| Ogun | South West | 0.83% [0.34–1.71%] | reliable | 3.6% / 3.2% | 68.1% | 42.2% | 92.1% | 6,512,195 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Ondo | South West | 0.23% [0.04–0.78%] | review | 1.8% / 2.2% | 27.2% | 47.1% | 90.4% | 5,422,399 | Domesticated | Verify enactment year in state gazette |
| Osun | South West | 0.43% [0.07–1.36%] | review | 1.6% / 1.7% | 40.7% | 52.9% | 92.0% | 4,494,970 | Domesticated | Post-2019 (2024 cited; verify gazette) |
| Oyo | South West | 0.14% [0.01–0.53%] | review | 0.7% / 1.2% | 48.7% | 50.8% | 90.0% | 8,127,483 | Domesticated | Pre-2019 (2017, amended 2022 cited; verify gazette) |
| Plateau | North Central | 1.50% [0.89–2.36%] | reliable | 4.3% / 4.9% | 84.0% | 44.2% | 65.0% | 4,807,502 | Domesticated | Pre-2019 (2005 cited; verify gazette) |
| Rivers | South South | 0.47% [0.15–1.08%] | review | 2.8% / 1.8% | 62.4% | 60.4% | 96.3% | 7,616,859 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Sokoto | North West | 0.38% [0.15–0.79%] | review | 0.7% / 1.2% | 90.5% | 11.5% | 73.7% | 6,501,265 | Domesticated | Verify enactment year in state gazette |
| Taraba | North East | 2.04% [0.67–4.69%] | reliable | 11.0% / 9.7% | 79.4% | 22.4% | 55.5% | 3,689,513 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Yobe | North East | 0.57% [0.28–1.03%] | review | 1.4% / 3.7% | 83.5% | 15.9% | 55.9% | 3,728,525 | Not yet | Not yet domesticated per 2026 tracker; verify state assembly status |
| Zamfara | North West | 0.06% [0.00–0.38%] | review | 0.7% / 1.5% | 78.0% | 8.7% | 65.0% | 5,990,131 | Domesticated | Verify enactment year in state gazette |

## Provisional candidate 3-state portfolios (illustrative, not selected)

Linked to the three rival explanations in [PhD plan](README.md) — **different meanings of inclusion**, **limited capacity**, and **unclear authority**:

| Portfolio | Illustrative states | Analytical rationale | Main risk / caveat |
|---|---|---|---|
| **Option A — Institutional & regional contrast** | **Lagos** (South West, pre-2019 cited) · **Kaduna** (North West, post-2019 cited) · **Ogun** (South West, not yet domesticated per tracker) | Pairs two neighboring South West states with opposite statutory status (Lagos vs. Ogun) alongside a post-2019 northern domesticator (Kaduna). Contrasts high urban/literacy and lower MPI (Lagos) with higher MPI and lower literacy (Kaduna, Ogun) to test capacity vs. statutory design vs. unclear authority. | Lagos child 5–17 estimate carries a `review` flag (`0.11%`); verify whether Lagos's pre-2019 disability agency structure makes administrative records comparatively accessible (selection-bias disclosure required). |
| **Option B — High-reliability northern-plus-southern spread** | **Plateau** (North Central, earliest cited pre-2019 law) or **Kano** (North West, pre-2019 amended 2020) · **Kaduna** (post-2019, `reliable`) or **Enugu** (South East, post-2019, `review`) · **Katsina** (North West) or **Taraba** (North East) (not yet domesticated, `reliable`) | Prioritizes states with `reliable` child 5–17 NDHS flags across early domesticator, post-2019 domesticator, and non-domesticated categories. | Higher security/logistics barriers and language diversity in parts of the North East and North West; choosing Enugu introduces a `review` child flag. |

## Five verification gates before finalizing case selection

1. **Primary state gazette verification:** Obtain official gazette copies (or verified state House of Assembly clerk certifications) for every shortlisted state to confirm exact enactment dates, amendments, disability-commission mandates, and education clauses — and confirm non-domestication status for states without a law.
2. **Comparable records access:** Confirm access to equivalent primary and junior-secondary records (circulars, funding/grant rules, complaint logs, and ministry guidance) over a matched time period.
3. **Independent DPO partner confirmation:** Identify an independent disabled people’s organization in each shortlisted state willing to co-review design, hypotheticals, and interpretation.
4. **Language and accessibility budgeting:** Account for local fieldwork languages, Nigerian Sign Language interpretation, accessible document formats, transport, and fair participation costs.
5. **Ethics clearance and bias disclosure:** Secure institutional ethics approval before any interviews or personal records access, and document any selection bias introduced by choosing safer or better-documented states.
