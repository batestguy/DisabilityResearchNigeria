# Measurement note: Waisath et al. (2022/2024) combined education indicator

Updated: `2026-12-30` · Milestone 1 deliverable per project handoff.

## Source bibliographic details

| Field | Detail |
|---|---|
| Authors | Willetta Waisath, Michael McCormack, Pam Stek, and Jody Heymann |
| Affiliation | WORLD Policy Analysis Center, UCLA Fielding School of Public Health |
| Title | *Dismantling barriers and advancing disability-inclusive education: an examination of national laws and policies across 193 countries* |
| Journal | *International Journal of Inclusive Education* (online 4 April 2022; assigned issue 28(10), 2088–2103 in 2024 — per literature matrix) |
| DOI | `https://doi.org/10.1080/13603116.2022.2058623` |
| Full-text PDF accessed | `https://equalfutures.org/sites/default/files/2023-10/Dismantling%20barriers%20and%20advancing%20disability-inclusive%20education%20%20an%20examination%20of%20national%20laws%20and%20policies%20across%20193%20countries.pdf` |
| Retrieval date | `2026-12-30` |
| Local verification | Full 17-page PDF downloaded into git-ignored `data/raw/waisath_2022_pdf.pdf` (SHA-256 verified in scratch manifest; 53,287 text characters extracted). Note: PDF page numbers are journal page numbers **plus 1** (e.g., PDF p. 7 = journal p. 6). |

## Exact published coding rule (verbatim extracts)

Quotations below are copied directly from the extracted PDF text, preserving page references.

### 1. Combined indicator definition — *PDF p. 7 (journal p. 6)*

> "To assess presence or absence of legislative 'guarantees to individualized supports and reasonable accommodation' to students with disabilities, we analysed whether or not legislation explicitly and authoritatively guarantees students with disabilities individualized supports and/or reasonable accommodations to support their education. In practice, individualized supports and reasonable accommodations include assistive devices, curricular adaptations, adjustments in exams or schedule, support of a note taker or interpreter, and more. In some cases, legislation articulates a range of specific adaptations available. In other cases, legislation guarantees students an individualized education plan, and in still others legislation extends a broad, general guarantee to personalized support or reasonable accommodation."

### 2. Immediate applicability, cost-sharing, and narrow-support exclusions — *PDF pp. 7–8 (journal pp. 6–7)*

> "As interpreted by the Committee on the Rights of Persons with Disabilities in General Comment No. 4, the CRPD mandates that countries’ duties to provide individualized supports and accommodations are 'immediately applicable and not subject to progressive realization' (Committee on the Rights of Persons with Disabilities 2016, 10); therefore, this indicator does not include legislative language which makes provision of supports subject to progressive realization. Nor does this category include legislative guarantees to accommodations that explicitly require financial contributions or cost-sharing to cover provision of supports, as does legislation in St. Kitts and Nevis [...] Finally, this categorization does not include guarantees to narrow forms of support (e.g. materials made available in Braille when no other supports or accommodations are guaranteed)."

### 3. Nested integration + support table category — *PDF p. 8 (journal p. 7), Table 1*

The combined indicator is reported jointly with mainstream integration (`N = 188` countries with available legislative data out of 193 UN member states). Categories in Table 1 are:
- `No educational guarantee`
- `No integration guaranteed`
- `Integration in mainstream schools`
- `Integration in mainstream schools and guaranteed individualized support` (note: **Table 8**, PDF p. 11 / journal p. 10, labels the equivalent top row `Integration in mainstream schools and guaranteed reasonable accommodation` — confirming the authors treat the two phrases interchangeably at the reporting level)
- `Guaranteed, unclear level of integration`

### 4. Federal-system rule — *PDF p. 5 (journal p. 4)*

> "All indicators reflect national-level constitutional, legislative, or policy guarantees. In countries where guarantees are set at the state or provincial level, the database captures information for the state or province with the lowest level of protection."

### 5. Instrument types and reference cut-off dates — *PDF p. 5 (journal p. 4)*

- **Original legislative texts** (education acts, child protection legislation, disability rights acts, anti-discrimination legislation — via UNESCO Observatory on the Right to Education and ILO NATLEX): **current as of June 2018**.
- **Non-legislative policy and government commitments** (UNESCO Observatory, Planipolis, UIS questionnaires, EC, government sites): **in place as of June 2018**.
- **Full constitutional texts and amendments** (government sites, Constitution Finder, others): **as of May 2017**.
- **School levels assessed** (*PDF p. 6 / journal p. 5*): `primary`, `beginning of secondary`, and `completion of secondary`. (Note: tuition-free and compulsory indicators include constitutions, legislation, and policies; the four disability-specific indicators — non-discrimination, guaranteed access, integration, and individualized supports/reasonable accommodation — are coded from **legislation**.)
- **Case law exclusion** (*PDF p. 7 / journal p. 6*): systematic analysis of case law is expressly outside scope.

### 6. Explicit study limitations acknowledged by the authors — *PDF p. 14 (journal p. 13)*

> "Given data limitations, this analysis does not assess other critical aspects of inclusion, including accessibility, teacher training, and issues that affect education levels beyond the completion of secondary education."

## Commentary: key analytical observations

1. **Disjunctive ("and/or") rule.** The wording `"individualized supports and/or reasonable accommodations"` means a single country satisfies the top combined category whether its statute guarantees *both* CRPD Article 24(2)(c) and 24(2)(e), *only* (c), or *only* (e) — provided the guarantee is explicit, authoritative, not progressively realized, not cost-shared, and not limited to a single narrow measure like Braille alone.
2. **Temporal mismatch with Nigeria's 2018 Act.** Nigeria's *Discrimination Against Persons with Disabilities (Prohibition) Act, 2018* was assented to and commenced on **17 January 2019** (Official Gazette No. 10, Vol. 106, 21 January 2019) — **seven months after** Waisath et al.'s June 2018 legislative cut-off. Any comparison between a 2026 coding of Nigerian law and Waisath et al.'s published 2018 snapshot must separate **changes in law** (enactment of the 2018 Act in Jan 2019) from **changes in measurement** (splitting (c) and (e)).
3. **Interchangeable labels in Tables 1 vs. 8.** Table 1 labels the top category `"guaranteed individualized support"` while Table 8 labels the same share `"guaranteed reasonable accommodation"` (both 65% overall / 122 of 188 countries through completion of secondary). That labeling swap illustrates the exact ambiguity our paper tests.

## Nigeria entry and missing supplements check

| Item checked | Status on `2026-12-30` | Details |
|---|---|---|
| Nigeria mentioned in paper PDF? | **No** | Zero occurrences of `"Nigeria"` in the 17-page PDF (`waisath_2022_pdf.txt`). No country-by-country table is published inside the article. |
| Supplemental coding manual / annex attached to PDF? | **Missing** | Not included in the 17-page PDF. Publisher supplementary files (if any) were not accessible from the open-access PDF. |
| Country-level raw data (WORLD / Equal Futures) | **Form-gated (not downloaded)** | Checked `https://www.worldpolicycenter.org/maps-data/data-download` -> redirects to `https://equalfutures.org/maps-data/data-download/disability-data-download`. Page states the dataset was `"Originally released in 2019 and updated in 2023"` and requires completing a contact form and accepting terms of use before downloading. No automated form submission was attempted. |
| Underlying legislative source repository | **Lead identified (not yet downloaded)** | Equal Futures `education-data-download` page (`https://equalfutures.org/maps-data/data-download/education-data-download`) identifies WORLD's public-use legislative repository on Harvard Dataverse: `https://doi.org/10.7910/DVN/LRXBGS`. |
| Nigeria's official Waisath et al. score | **Unavailable / unverified** | Do **not** guess or infer Nigeria's published score. Request/download the Equal Futures dataset manually with terms acceptance if historical score comparison is needed. |

## Reproducibility and approximation protocol

Because the full internal WORLD coding manual, inter-coder decision logs, and exact edge-case thresholds are **not** published in the article, an exact replication of Waisath et al. is **not possible from the article PDF alone**. In `Paper/pilot_comparison.md`, our application of the combined indicator is therefore explicitly labelled an **approximation of Waisath et al. (2022/2024)** under the following operational assumptions:

| Assumption | Basis in paper | Operational rule used in pilot |
|---|---|---|
| A1. Legal layer coded | PDF p. 5 & p. 7 (disability indicators from legislation) | Evaluate **federal statutes only** in Layer A (Disability Act 2018 alone) and Layer B (Act 2018 + Constitution 1999 + CRA 2003 + UBE Act 2004 + NCPWD Regulations 2023 noted separately). Keep non-binding National Policy (NPIE 2023) in a separate column. |
| A2. Disjunctive test | PDF p. 7 (`"and/or"`) | Combined indicator is `Met` if *either* an explicit, authoritative individualized-support duty *or* an explicit, authoritative reasonable-accommodation duty is present (not progressive, not cost-shared, not single-narrow-support-only). |
| A3. "Narrow support" boundary | PDF p. 8 (excludes `"Braille when no other supports"`), PDF p. 7 (lists `"assistive devices"`) | Flag whether `"educational assistive devices"` (s. 17(3)) + `"special facilities"` (s. 18(1)(b)) + `"most appropriate language, mode and means"` (s. 20) collectively exceed the `"narrow support"` exclusion — treat this as an **explicit judgment call** requiring second-reader review. |
| A4. Federalism caveat | PDF p. 5 (lowest-protection state rule) | Federal pilot **cannot** assign a national Nigerian score under Waisath et al.'s lowest-state rule because state-level laws (36 states + FCT) are outside the federal pilot corpus. That rule is deferred to PhD Study 2. |
| A5. Public vs. private schools | PDF p. 5 (`"extended to public education"`) | Report public-school and private-school coverage separately so statutory scope limits remain visible. |
| A6. Remedy independence | Not scored separately in Waisath et al. | Following `Paper/codebook.md`, score enforcement/remedies in a separate column so missing complaint routes do not silently erase substantive duties. |
