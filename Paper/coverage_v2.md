# Search collection coverage and exploratory reranking

The expanded collection contains **91 domestic provisions**, up from **80**, including eleven building-access regulations checked against the Gazette. It uses the original seven queries and six search methods. The [original corpus](../data/processed/federal_provisions.jsonl), [baseline benchmark](../data/processed/retrieval_baseline_results.json) and [sensitivity rankings](../data/processed/retrieval_sensitivity.csv) remain available as the historical pilot. The expanded rankings have no new relevance labels or performance scores.

## Available sources and screening

The domestic collection covers five federal instruments. Only S04 was screened for additions in this revision. The other rows inherit the pilot's extraction and verification limits. See the [source register](source_register.md) for editions, locations and authority.

| Source | Available text and scope of screening | Indexed in pilot | Indexed in this revision |
|---|---|---:|---:|
| S03 Disability Act | Whole Act in HTML with selected Gazette pages checked; all 58 numbered sections indexed. Schedules and forms remain outside the search collection. | 58 | 58 |
| S04 Accessibility Regulations | Official Gazette PDF with 172 numbered regulations and schedules. The eleven additions below were checked in full against the relevant body pages. Existing records were retained. | 8 | 19 |
| S05 Constitution | Full updated PDF; inherited selection of ss. 6(6)(c), 12, 18, 42 and 46. Other provisions were outside the pilot extraction. | 5 | 5 |
| S06 Child’s Rights Act | Full available PDF; inherited selection of ss. 10, 15 and 16. Other provisions were outside the pilot extraction. | 3 | 3 |
| S12 Universal Basic Education Act | Full available PDF; inherited selection of ss. 1–4, 6 and 15. Other provisions were outside the pilot extraction. | 6 | 6 |

The S04 pilot includes Regulations 1–2, 155 and 168–172. Besides those and the eleven additions, Regulations 3–11, 17–58, 63–111, 113–124, 126–154 and 156–167 remain outside the search collection. The revision screened the rules flagged in the referee report and the express indoor-restroom cross-reference. The other ranges were not screened systematically for relevance. In particular, Regulations 6–8 provide cross-referenced ramp, handrail and clearance details. Regulation 115 expressly applies Regulation 15 to stairs and steps inside a building, and Regulation 15(1)(d) in turn invokes Regulation 16. Regulation 16 includes terms specific to outdoor stairs. Check those terms before applying an individual requirement indoors. The schedules contain figures referenced by the indexed rules and are outside the collection. Consult the Gazette for dimensional or site compliance decisions. [Official Gazette, S.I. 51, PDF pp. 9–16, 52 and 69 onward](https://ncpwd.gov.ng/pdfs/44document.pdf#page=9).

Treaty and regional comparator texts stay outside the domestic index. State law, case law, nonbinding education policy and examination-board procedures are outside this search collection. Administrative exam documents need a separate search and an assessment of the applicable board, sitting and procedure.

## Provisions added from the Gazette

S04 was made by the Governing Council of the National Commission for Persons with Disabilities under Disability Act s. 56 and published in the Federal Republic of Nigeria Official Gazette, Extraordinary No. 122, Vol. 110, 7 July 2023, as S.I. No. 51. The source register records retrieval on 30 December 2026. The revised extraction was checked on 1 January 2027 against the rendered pages of the local Gazette PDF. Regulation 2 identifies covered bodies, structures and activities, and Regulation 155 explicitly requires schools and other education centres to comply. Which building standard applies depends on the feature and facts and the instrument's application to the institution. [Official Gazette, application](https://ncpwd.gov.ng/pdfs/44document.pdf#page=9) · [Official Gazette, schools](https://ncpwd.gov.ng/pdfs/44document.pdf#page=63).

| Regulation | PDF page | Gazette page | Subject or condition |
|---|---:|---|---|
| 12 | 15 | B1355 | Exterior ramp where gradient exceeds 1:20, incorporating criteria in Reg. 6. |
| 13 | 15 | B1355 | Exterior ramp handrails, widths and landings, including a 1:12 slope limit for a ramp in a public building in this provision. |
| 14 | 15 | B1355 | Contrasting tactile markings at both ends of the ramp. |
| 15 | 15–16 | B1355–B1356 | Stairs and steps, including risers, treads, landings, handrails and tactile warnings. Reg. 115 applies this provision indoors. |
| 16 | 16 | B1356 | Stair handrail, clearance and surface details, including express outdoor rules. |
| 59 | 31–32 | B1371–B1372 | Accessible restroom provision and features, including a restroom on each floor of a multi-storey building. |
| 60 | 32–33 | B1372–B1373 | Toilet positioning, space, fittings and grab bars. |
| 61 | 33 | B1373 | Washbasin and nearby fittings. |
| 62 | 33 | B1373 | Accessible washroom provision and features in a public building. |
| 112 | 51 | B1391 | Interior ramp instead of a platform lift where there are minimal elevations, with maximum slope of 1:15. |
| 125 | 55 | B1395 | Expressly applies Regulations 59–62 to indoor restrooms and washrooms. |

Regulations 12–16 sit in the exterior routes chapter. Regulation 112 provides a distinct interior ramp rule. Regulations 59–62 sit under outdoor amenities and Regulation 125 carries them indoors. These are built-environment requirements. Conclusions about classroom adjustments, exam time or access to timely remedies need their own authority. [Official Gazette, ramps and stairs](https://ncpwd.gov.ng/pdfs/44document.pdf#page=15) · [Restrooms and washrooms](https://ncpwd.gov.ng/pdfs/44document.pdf#page=31) · [Interior ramps](https://ncpwd.gov.ng/pdfs/44document.pdf#page=51) · [Indoor stairs and steps](https://ncpwd.gov.ng/pdfs/44document.pdf#page=52) · [Indoor washrooms](https://ncpwd.gov.ng/pdfs/44document.pdf#page=55).

## Exploratory rankings

The [expanded rankings](../data/processed/retrieval_sensitivity_v2.csv) report the five earlier and five expanded results for each of 42 query-method pairs. In 32 pairs the order or membership changed, and in 25 the membership changed. At least one newly indexed rule entered the top five in nine pairs. All six methods returned four or five of the additions for Q6, the school building query. The expanded BM25 result placed Regulations 59, 112, 13 and 62 above Disability Act s. 8. Before the change, none of the four regulations was available to any method.

Two methods surfaced newly indexed building rules for Q3, the extra exam time scenario. BM25 returned Reg. 60 in fourth place. The four new provisions returned by the eight-component latent search address ramps, stair design and accessible restrooms. Inspection of those passages gives no authority for extra exam time. For Q2, both BM25 lists contain Disability Act s. 57, which may assist interpretation of accommodation alongside an operative duty. The old trap label has no role in the expanded analysis.

Future practitioner relevance decisions should distinguish direct authority for the scenario, supporting or contrary evidence, unrelated passages and unresolved relevance. For example, Reg. 125 supplies a direct indoor cross-reference for a washroom question within scope, and Reg. 155 supports school applicability. The Child’s Rights Act s. 15(7) is potentially contrary evidence for Q1 where that Act governs, and a toilet fixture rule is unrelated to extra exam time. A reference's legal status, scope, and conflicts still require review. The examples illustrate how to read retrieved material. No new reference sets were assigned. The five documents ranged from 231 to 1,742 words before expansion and from 236 to 1,742 words after expansion, counting extracted headings and body with whitespace splitting. These counts do not measure review time or search efficiency.

## Reproduction

Place the [Gazette PDF](https://ncpwd.gov.ng/pdfs/44document.pdf) at `data/raw/ncpwd_44_pdf.pdf`. The raw directory is local. The checked PDF's SHA-256 is `04bb8bec217b6ca01fa3ac3e5b5893ed619b2970ea7cb4b81f4ba2c047f28b05`. Use the existing project Python environment with NumPy, scikit-learn and PyMuPDF.

```powershell
python -B scripts/build_coverage_v2.py
python -B -m unittest discover -s tests
```

The builder reads the frozen pilot corpus and sensitivity rankings, filters to the domestic records and appends complete operative blocks for the eleven added regulations. Boundaries use the next provision number on the Gazette body pages. Alternating marginal headings and page headers are omitted, and the added records retain numbered subparagraphs, body line breaks and both PDF and Gazette pages. The script writes [the versioned corpus](../data/processed/federal_provisions_v2.jsonl) and [rankings](../data/processed/retrieval_sensitivity_v2.csv). It refits BM25, TF-IDF and latent semantic analysis at 8, 16, 32 and 64 dimensions on the expanded collection. It uses the original tokenization and tie handling. The tests check baseline records, new IDs, continuations between pages, locus in the Gazette and the ranking artifact. A checkout without the local Gazette PDF skips the source re-extraction test.
