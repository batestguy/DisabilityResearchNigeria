# Search log and novelty check

Updated: `2026-12-30` · Companion to [Findings and open questions](findings.md) and [Literature matrix](literature_matrix.md).

## Search metadata

| Field | Record |
|---|---|
| Search date | `2026-12-30` |
| Languages searched | English only |
| Primary scholarly API planned | OpenAlex via `openalex_cli.py` (skill `literature-search-openalex`) |
| OpenAlex CLI outcome | **Blocked on Windows**: all 3 queries exited with `ModuleNotFoundError: No module named 'fcntl'` inside `science_skills_common/http_client.py` (line 62). Because the skill requires using the CLI only and forbids calling the API directly via raw HTTP/curl, OpenAlex API queries were **not** executed via workaround. |
| Supplementary search executed | Web search (`search_web` tool) covering the 3 planned query themes, `site:ajol.info`, `site:worldpolicycenter.org`, `site:dataverse.harvard.edu`, and targeted checks for Nigerian court cases and statutory texts. |
| OpenAlex terms / license note | First-time setup recorded on `2026-12-30`. Before retrying OpenAlex on a POSIX environment or after a Windows compatibility fix, review terms at `https://developers.openalex.org/` and verify the license of every retrieved paper. |
| Limits | Not a systematic review. Paywalled legal databases (Westlaw, HeinOnline, LexisNexis, Nigerian Weekly Law Reports), institutional Google Scholar exports, print Nigerian law journals, and non-English literature remain unsearched. |

## Query log

### A. Planned OpenAlex API queries (blocked — 0 records retrieved)

| ID | Date | Engine | Exact query string | Records returned | Status / note |
|---|---|---|---|---|---|
| OA-1 | `2026-12-30` | OpenAlex CLI | `Nigeria ("inclusive education" OR "reasonable accommodation") ("Article 24" OR CRPD)` | — | Failed before request: `ModuleNotFoundError: No module named 'fcntl'` in `science_skills_common/http_client.py`. |
| OA-2 | `2026-12-30` | OpenAlex CLI | `("individualized support" OR "individualised support") disability legislation` | — | Failed identically (`fcntl`). |
| OA-3 | `2026-12-30` | OpenAlex CLI | `("treaty implementation" OR "legal alignment") ("semantic search" OR "text similarity")` | — | Failed identically (`fcntl`). |

### B. Executed web searches (substituting for initial scoping)

Because `search_web` returns synthesized summaries with selected citation redirects rather than total database hit counts or exhaustive pagination, `Records returned` is recorded as `summarized hits (count not exposed)`.

| ID | Date | Scope / query string | Sources surfaced | Screened / kept notes |
|---|---|---|---|---|
| W-1 | `2026-12-30` | `Nigeria "inclusive education" "reasonable accommodation" "Article 24" CRPD "individualized support" OR "individualised support"` | UN CRPD, NCPWD SOPs lead, JONAPWD, UNILAG, RODRA | No Nigerian study returned that empirically separates CRPD Art. 24(2)(c) from 24(2)(e) in federal statutory coding. |
| W-2 | `2026-12-30` | `site:ajol.info Nigeria "inclusive education" "reasonable accommodation" CRPD "Article 24"` | AJOL indexed papers, `rsujilclijournal.com.ng`, `archive.org` | Confirms active Nigerian doctrinal literature linking the 2018 Act to CRPD Art. 24; full-text screening pending. |
| W-3 | `2026-12-30` | `site:ajol.info "reasonable accommodation" "Nigeria" "Disability Act" "education"` | AJOL papers, `rsujilclijournal.com.ng`, `tsuniversity.edu.ng` | Consistent theme: law-practice gap, infrastructure/personnel deficits, weak state domestication. |
| W-4 | `2026-12-30` | `"Nigeria" "24(2)(c)" "24(2)(e)" OR "reasonable accommodation" "individualized support measures" education` | UN CRPD, NCPWD SOPs mention, UWI, UP.ac.za, `rsujilclijournal.com.ng` | Confirms both clauses are discussed doctrinally as part of Art. 24, but no structured Nigerian statutory audit splitting the two duties was returned. |
| W-5 | `2026-12-30` | `"reasonable accommodation" "individualized support" OR "individualised support" Nigeria disability education law study OR article` | `rsuppljournal.com.ng`, `ui.edu.ng`, `rsupubliclawjournal.com.ng`, `rsujilclijournal.com.ng` | Candidate Nigerian law-journal articles flagged for full-text check (see screening table below). |
| W-6 | `2026-12-30` | `"individualized support" OR "individualised support" disability legislation education comparative study` | Comparative US IDEA / UK Equality Act literature, MDPI, NIH/PMC, UNIBEN | Context for comparative individualized support mechanisms (IEPs, EHC plans). |
| W-7 | `2026-12-30` | `"treaty implementation" OR "legal alignment" "semantic search" OR "text similarity" human rights OR legislation` | CEUR-WS, Brill, UK National Archives, Free.Law, `ailawlibrarians.com` | Confirms computational legal alignment & semantic retrieval precedents outside Nigerian disability law. |
| W-8 | `2026-12-30` | `"Waisath" "Dismantling barriers and advancing disability-inclusive education" "individualized" "reasonable accommodation" coding rules Nigeria` | WORLD Policy Center, Equal Futures, ERIC, Taylor & Francis, Agora Policy | Led to direct PDF download of Waisath et al. (2022/2024) and Equal Futures data portal. |
| W-9 | `2026-12-30` | `site:worldpolicycenter.org/maps-data/data-download disability` and `site:dataverse.harvard.edu "WORLD Policy Analysis Center" disability education` | `worldpolicycenter.org`, `equalfutures.org` (links to Harvard Dataverse DOI `10.7910/DVN/LRXBGS`) | Country-level disability dataset is form-gated on Equal Futures; legislative source corpus DOI identified (`10.7910/DVN/LRXBGS`). |
| W-10 | `2026-12-30` | `"Section 15(7)" "Child's Rights Act" Nigeria "mental disabilities" court OR case OR repeal OR amended` | PLAC, `ui.edu.ng`, `up.ac.za`, `verazadvocates.com.ng` | No federal repeal or landmark judgment striking down s. 15(7) surfaced; flagged for formal Nigerian case-law database check. |
| W-11 | `2026-12-30` | `Nigeria court case "Discrimination Against Persons with Disabilities" "section 17" OR "section 18" OR "education" 2019..2026` | `rsuppljournal.com.ng`, `distantreader.org`, `wfd.org`, Punch NG | Literature indicates a dearth of reported education judgments under ss. 17–18; requires formal law-report verification before asserting absence. |
| W-12 | `2026-12-30` | `"Nigeria" "Disability Act 2018" "CRPD" legal analysis journal article Arimoro OR Adeola OR Umeh` | `uwl.ac.uk`, `ajol.info`, `up.ac.za` (ADRY), `ezenwaohaetorc.org` | Background doctrinal critiques (including Arimoro's critique of "differential treatment" and constitutional s. 42 omissions). |
| W-13 | `2026-12-30` | `Nigeria states domesticated Disability Act 2018 how many states 2024 2025 2026` | FIJ NG, Punch NG, VON, Premium Times, WFD | Secondary trackers report ~25 states domesticated (11 outstanding) as of 2026; primary state gazettes NOT yet verified (for PhD Study 2). |

## New candidate sources flagged for full-text screening

All entries below came from web-search metadata/snippets only; **none** have been read in full yet and **none** are treated as verified findings until retrieved.

| Candidate lead | Source / host surfaced | Relevance to project | Screening status |
|---|---|---|---|
| Rivers State University Public Law / Private Law / Int. Law journal articles on disability education and reasonable accommodation in Nigeria | `rsuppljournal.com.ng`, `rsupubliclawjournal.com.ng`, `rsujilclijournal.com.ng` | May discuss 2018 Act ss. 17–20 alongside African Disability Protocol (ratified by Nigeria Oct 2023 — date to verify against AU treaty list) and CRPD Art. 24. | **Pending full-text retrieval** (verify exact authors, titles, years, DOIs) |
| University of Ibadan Law Journal / repository paper on disability education & CRA s. 15(7) | `ui.edu.ng` | Potential critique of CRA 2003 s. 15(7) and CRPD Art. 24 alignment. | **Pending full-text retrieval** |
| NCPWD *National Standard Operating Procedures (SOPs) on Inclusion and Access of Pre-Tertiary Education* | Referenced via `ncpwd.gov.ng` | Potential subsidiary/operational policy source on reasonable accommodation in pre-tertiary schools. | **Pending retrieval** (check whether binding guideline or policy SOP, version, date) |
| WORLD Policy Analysis Center legislative repository | `https://doi.org/10.7910/DVN/LRXBGS` (Harvard Dataverse) | May hold the exact pre-June 2018 Nigerian legislative PDFs coded in Waisath et al. (2022/2024). | **Pending retrieval** (check access rules & files) |
| Equal Futures Disability Data Download (2019, updated 2023) | `https://equalfutures.org/maps-data/data-download/disability-data-download` | Contains Nigeria's updated indicator scores (2023 update vs 2018 paper cut-off). | **Form-gated** (free public-use data requiring contact form & terms acceptance) |
| Protocol to the African Charter on Human and Peoples' Rights on the Rights of Persons with Disabilities in Africa (2018) | Referenced in secondary legal articles | Regional treaty layer reported as ratified by Nigeria in 2023; verify AU ratification status & date before adding to corpus. | **Pending official AU verification** |

## Novelty check verdict (provisional)

**Finding as of `2026-12-30`:** Within the web searches executed above, **no published study was found** that (a) empirically reconstructs the Waisath et al. combined education indicator on Nigeria's enacted federal statutes, (b) systematically splits CRPD Article 24(2)(c) (*reasonable accommodation*) from Article 24(2)(e) (*individualized support measures*) across duty holder, trigger, exceptions, and remedy, and (c) benchmarks keyword versus meaning-based automated retrieval on the same provisions.

**Important caveat — no priority claim established:** This check is **incomplete**. OpenAlex API queries failed due to a Windows incompatibility in the local skill helper, and paywalled law journals, print Nigerian legal periodicals, institutional repositories, dissertations, and reported Nigerian case law (e.g., NWLR, LPELR) were not searched. Re-run the three structured queries in OpenAlex (once fixed or on a compatible environment), Google Scholar, AJOL (full paginated browse), and institutional legal databases before making any originality claim in a manuscript.

## Targeted follow-up, 1 January 2027

Public web searches combined Nigerian inclusive education with visual impairment and student perspectives, disability legislation with section 15(7), and examination accommodation with Nigeria, WAEC and NECO. Follow-up terms included section 17, disability, education and judgments on NigeriaLII, LawCareNigeria and the National Industrial Court judgment site. No controlling judgment was verified in this pass. This is a search limitation. Formal NWLR, LPELR, AJOL, Scholar and OpenAlex coverage remains incomplete.

- [Brydges and Mkandawire (2017)](https://eric.ed.gov/?id=EJ1130427), ERIC abstract EJ1130427. Interviews in Lagos in 2013. Used only for historical student perspectives.
- [Oyeyemi (2025)](https://doi.org/10.29053/adry.v13i4.5529), African Disability Rights Yearbook 13, 71–97, [local source URL](https://www.adry.up.ac.za/images/adry/volume13_2025/Chapter_Oyeyemi_2025.pdf), especially section 5.1. Full PDF saved as oyeyemi_2025.pdf. Legal commentary, not controlling authority.
- [Ewa (2014)](https://jep.actavia.cz/pdfs/jep/2014/02/08.pdf), Journal of Exceptional People, volume 2, number 5. Three-page review saved as ewa_review_2014.pdf. Locate Ajuwon’s original 2012 chapter before using its findings.
- The ministry copy of the inclusive education policy and a fresh copy of Biermann’s paper timed out during local retrieval. Keep the existing policy copy qualified. S19–S23 are now downloaded. Filenames in order are waec_sc_2026.pdf, neco_internal_timetable_2026.pdf, un_gc6.pdf, un_gc7.pdf and un_gc2.pdf.

## Literature and theory update

[Focused literature synthesis](evidence_synthesis.md) · [Screening decisions](screening_register.csv) · [Seven research questions and rival explanations](analytical_framework.md)
