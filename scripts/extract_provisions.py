"""Extract traceable legal provisions from local raw sources into JSONL and CSV.

Run command (from repository root):
    python scripts/extract_provisions.py

Inputs (git-ignored raw downloads under data/raw/):
    - un_crpd_full_pdf.pdf          (S01: UN CRPD, A/RES/61/106)
    - disability_act_podus_html.html (S03: Disability Act 2018 HTML copy; key Gazette
                                      pages visually verified in ncpwd.gov.ng/pdfs/6document.pdf)
    - ncpwd_44_pdf.pdf              (S04: Accessibility Regulations 2023, S.I. No. 51)
    - constitution_fao_pdf.pdf      (S05: Constitution of Nigeria 1999, updated 2023)
    - cra_2003_plac_pdf.pdf         (S06: Child's Rights Act 2003, Cap C50 LFN 2004)
    - ube_act_2004_pdf.pdf          (S12: Compulsory, Free Universal Basic Education Act, 2004)
    - au_adp_2018_pdf.pdf           (optional S10: African Disability Protocol 2018, if present)

Outputs:
    - data/processed/federal_provisions.jsonl
    - data/processed/federal_provisions_summary.csv

Only uses Python standard library + PyMuPDF (fitz) + BeautifulSoup (bs4).
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup
import fitz  # PyMuPDF

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "raw"
PROCESSED_DIR = REPO_ROOT / "data" / "processed"


def clean_ws(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_pdf_pages(pdf_path: Path) -> list[tuple[int, str]]:
    doc = fitz.open(pdf_path)
    return [(i + 1, page.get_text("text")) for i, page in enumerate(doc)]


def join_pages(pages: list[tuple[int, str]]) -> str:
    return "\n\n".join(f"<<<PAGE:{p}>>>\n{t}" for p, t in pages)


def page_of(joined: str, pos: int) -> str:
    markers = list(re.finditer(r"<<<PAGE:(\d+)>>>", joined[:pos]))
    return f"PDF p. {markers[-1].group(1)}" if markers else "unknown"


def strip_page_markers(text: str) -> str:
    return clean_ws(re.sub(r"<<<PAGE:\d+>>>", "", text))


def parse_disability_act_sections(text: str) -> list[dict]:
    """Parse 'Section N : Heading ...' blocks from Disability Act HTML text.

    Kept as a pure function so unit tests can exercise messy whitespace/line breaks.
    """
    pat = re.compile(
        r"(?:^|\n)\s*Section\s*\n*\s*(\d{1,2})\s*\n*\s*:\s*([^\n#]+?)(?:\s*\n*\s*#\s*\n*|\n)",
        re.IGNORECASE,
    )
    matches = list(pat.finditer(text))
    records = []
    for idx, m in enumerate(matches):
        sec_num = int(m.group(1))
        if sec_num < 1 or sec_num > 58:
            continue
        heading = clean_ws(m.group(2).rstrip("."))
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]
        # Trim trailing website boilerplate after section 58
        if sec_num == 58:
            cut = re.search(r"\n\s*Related Nigerian laws", body, re.IGNORECASE)
            if cut:
                body = body[: cut.start()]
        # Trim stray subheading duplicated right before Section 20
        body = re.sub(r"\n\s*Appropriate mode of education for persons with disabilities\.?\s*$", "", body, flags=re.IGNORECASE)
        body = clean_ws(body)
        if not body:
            continue
        records.append(
            {
                "provision_id": f"S03:s.{sec_num}",
                "source_id": "S03",
                "instrument": "Discrimination Against Persons with Disabilities (Prohibition) Act, 2018",
                "legal_status": "federal_statute",
                "section_number": f"s. {sec_num}",
                "heading": heading,
                "text": body,
                "page_ref": "HTML copy (Gazette pp. A101/A104/A105/A114/A116/A120/A121 visually checked)",
                "source_file": "data/raw/disability_act_podus_html.html",
            }
        )
    return records


def extract_s01_crpd(pdf_path: Path) -> list[dict]:
    pages = extract_pdf_pages(pdf_path)
    joined = join_pages(pages)
    specs = [
        ("Art. 2", r"Article 2\s*\n\s*Definitions", r"Article 3\s*\n\s*General principles", "Definitions"),
        ("Art. 5", r"Article 5\s*\n\s*Equality and non-discrimination", r"Article 6\s*\n\s*Women with disabilities", "Equality and non-discrimination"),
        ("Art. 9", r"Article 9\s*\n\s*Accessibility", r"Article 10\s*\n\s*Right to life", "Accessibility"),
        ("Art. 24", r"Article 24\s*\n\s*Education", r"Article 25\s*\n\s*Health", "Education"),
    ]
    out = []
    art24_text = ""
    art24_page = ""
    for sec_num, start_pat, end_pat, heading in specs:
        ms = re.search(start_pat, joined, re.IGNORECASE)
        me = re.search(end_pat, joined, re.IGNORECASE)
        if not (ms and me and me.start() > ms.start()):
            raise ValueError(f"Could not extract CRPD {sec_num}")
        pg_start = page_of(joined, ms.start())
        pg_end = page_of(joined, me.start())
        pg = pg_start if pg_start == pg_end else f"{pg_start}-{pg_end.replace('PDF p. ', '')}"
        body = strip_page_markers(joined[ms.start():me.start()])
        out.append(
            {
                "provision_id": f"S01:{sec_num.replace(' ', '')}",
                "source_id": "S01",
                "instrument": "UN Convention on the Rights of Persons with Disabilities (A/RES/61/106)",
                "legal_status": "binding_treaty",
                "section_number": sec_num,
                "heading": heading,
                "text": body,
                "page_ref": pg,
                "source_file": "data/raw/un_crpd_full_pdf.pdf",
            }
        )
        if sec_num == "Art. 24":
            art24_text = body
            art24_page = "PDF p. 18"

    # Extract Article 24(2)(a)-(e) individually for traceable obligation-level audit
    m2 = re.search(r"2\.\s+In realizing this right, States Parties shall ensure that:", art24_text)
    m3 = re.search(r"3\.\s+States Parties shall enable persons with disabilities", art24_text)
    if not (m2 and m3):
        raise ValueError("Could not locate CRPD Article 24(2) block")
    block = art24_text[m2.end():m3.start()]
    letter_pat = re.compile(r"\(([a-e])\)\s+")
    lmatches = list(letter_pat.finditer(block))
    sub_headings = {
        "a": "Non-exclusion from general education",
        "b": "Inclusive, quality and free primary and secondary access",
        "c": "Reasonable accommodation",
        "d": "Support within the general education system",
        "e": "Effective individualized support measures",
    }
    for i, lm in enumerate(lmatches):
        letter = lm.group(1)
        s = lm.start()
        e = lmatches[i + 1].start() if i + 1 < len(lmatches) else len(block)
        sub_body = clean_ws(block[s:e])
        out.append(
            {
                "provision_id": f"S01:Art.24(2)({letter})",
                "source_id": "S01",
                "instrument": "UN Convention on the Rights of Persons with Disabilities (A/RES/61/106)",
                "legal_status": "binding_treaty",
                "section_number": f"Art. 24(2)({letter})",
                "heading": sub_headings[letter],
                "text": sub_body,
                "page_ref": art24_page,
                "source_file": "data/raw/un_crpd_full_pdf.pdf",
            }
        )
    return out


def extract_s03_disability_act(html_path: Path) -> list[dict]:
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8", errors="replace"), "html.parser")
    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()
    text = soup.get_text("\n", strip=True)
    recs = parse_disability_act_sections(text)
    # Deduplicate by provision_id while checking for complete 1..58 sequence
    by_id = {}
    for r in recs:
        by_id.setdefault(r["provision_id"], r)
    ordered = [by_id[f"S03:s.{n}"] for n in range(1, 59) if f"S03:s.{n}" in by_id]
    return ordered


def extract_s04_ncpwd_regulations(pdf_path: Path) -> list[dict]:
    pages = extract_pdf_pages(pdf_path)
    joined = join_pages(pages)
    # Anchor past the Table of Contents (starts at CHAPTER ONE on PDF p. 9)
    body_start_match = re.search(r"makes the following Regulations", joined, re.IGNORECASE)
    if not body_start_match:
        raise ValueError("Could not locate body start in NCPWD Accessibility Regulations 2023")
    body = joined[body_start_match.end():]
    offset = body_start_match.end()

    specs = [
        (1, r"\n\s*1\.\s+The objectives of these Regulations", r"\n\s*2\.\s+These Regulations shall apply", "Objectives"),
        (2, r"\n\s*2\.\s+These Regulations shall apply", r"\n\s*CHAPTER TWO", "Application"),
        (155, r"\n\s*155\.\s+Schools and other education centres", r"\n\s*156\.\s*[—\-]?\(1\)", "Schools and Education Centres"),
        (168, r"\n\s*168\.\s*[—\-]?\(1\)", r"\n\s*169\.\s*[—\-]?\(1\)", "Administrative penalty"),
        (169, r"\n\s*169\.\s*[—\-]?\(1\)", r"\n\s*CHAPTER FIVE", "Powers to seal off building"),
        (170, r"\n\s*170\.\s+The Commission may", r"\n\s*171\.\s+In these Regulations", "Issuance of guidelines"),
        (171, r"\n\s*171\.\s+In these Regulations", r"\n\s*172\.\s+These Regulations may be cited", "Interpretation"),
        (172, r"\n\s*172\.\s+These Regulations may be cited", r"\(Accessibility\)\s*Regulations,\s*2023\.", "Citation"),
    ]
    out = []
    for rnum, sp, ep, heading in specs:
        ms = re.search(sp, body, re.IGNORECASE)
        me = re.search(ep, body, re.IGNORECASE)
        if not (ms and me and me.start() > ms.start()):
            raise ValueError(f"Could not extract NCPWD Regulation {rnum}")
        pg_s = page_of(joined, offset + ms.start())
        pg_e = page_of(joined, offset + me.start())
        pg = pg_s if pg_s == pg_e else f"{pg_s}-{pg_e.replace('PDF p. ', '')}"
        txt = strip_page_markers(body[ms.start():me.start()])
        out.append(
            {
                "provision_id": f"S04:r.{rnum}",
                "source_id": "S04",
                "instrument": "Persons with Disabilities (Accessibility) Regulations, 2023 (S.I. No. 51)",
                "legal_status": "subsidiary_regulation",
                "section_number": f"Reg. {rnum}",
                "heading": heading,
                "text": txt,
                "page_ref": pg,
                "source_file": "data/raw/ncpwd_44_pdf.pdf",
            }
        )
    return out


def extract_s05_constitution(pdf_path: Path) -> list[dict]:
    pages = extract_pdf_pages(pdf_path)
    joined = join_pages(pages)
    # Skip Table of Contents (body starts well after PDF p. 20)
    toc_end = re.search(r"<<<PAGE:25>>>", joined)
    body = joined[toc_end.start():] if toc_end else joined
    offset = toc_end.start() if toc_end else 0
    specs = [
        (
            "s. 6(6)(c)",
            r"\(c\)\s+shall not, except as otherwise provided by this Constitution",
            r"\(d\)\s+shall not, as from the date when this section",
            "Judicial powers — non-justiciability of Chapter II",
        ),
        (
            "s. 12",
            r"12\.\s+Implementation of treaties",
            r"CHAPTER II",
            "Implementation of treaties",
        ),
        (
            "s. 18",
            r"18\.\s+Educational objectives",
            r"19\.\s+Foreign policy objectives",
            "Educational objectives (Chapter II)",
        ),
        (
            "s. 42",
            r"42\.\s+Right to freedom from discrimination",
            r"43\.\s+Right to acquire and own immovable property",
            "Right to freedom from discrimination",
        ),
        (
            "s. 46",
            r"46\.\s+Special jurisdiction of High Court and legal aid",
            r"PART II|CHAPTER V",
            "Special jurisdiction of High Court and legal aid",
        ),
    ]
    out = []
    for sec_num, sp, ep, heading in specs:
        ms = re.search(sp, body, re.IGNORECASE)
        if not ms:
            raise ValueError(f"Could not find Constitution {sec_num} start")
        me = re.search(ep, body[ms.end():], re.IGNORECASE)
        if not me:
            raise ValueError(f"Could not find Constitution {sec_num} end")
        end_idx = ms.end() + me.start()
        pg_s = page_of(joined, offset + ms.start())
        pg_e = page_of(joined, offset + end_idx)
        pg = pg_s if pg_s == pg_e else f"{pg_s}-{pg_e.replace('PDF p. ', '')}"
        pid_slug = sec_num.replace(" ", "")
        out.append(
            {
                "provision_id": f"S05:{pid_slug}",
                "source_id": "S05",
                "instrument": "Constitution of the Federal Republic of Nigeria, 1999 (updated 2023)",
                "legal_status": "constitution",
                "section_number": sec_num,
                "heading": heading,
                "text": strip_page_markers(body[ms.start():end_idx]),
                "page_ref": pg,
                "source_file": "data/raw/constitution_fao_pdf.pdf",
            }
        )
    return out


def extract_s06_cra(pdf_path: Path) -> list[dict]:
    pages = extract_pdf_pages(pdf_path)
    joined = join_pages(pages).replace("\xa0", " ")
    # Skip arrangement of sections (body begins past page 15)
    anchor = re.search(r"<<<PAGE:18>>>", joined)
    if not anchor:
        raise ValueError("Could not locate page 18 in Child's Rights Act PDF")
    body = joined[anchor.start():]
    offset = anchor.start()

    specs = [
        ("s. 10", r"\(1\)\s*A child shall not be subjected to any form of discrimination", r"11\.\s+Right to dignity", "Right to freedom from discrimination"),
        ("s. 15", r"15\.\s+Right of a child to free, compulsory and universal primary education", r"16\.\s+Right of a child in need", "Right to free, compulsory and universal basic education (incl. s. 15(7))"),
        ("s. 16", r"16\.\s+Right of a child in need of special protection measure", r"17\.\s+Right of the unborn child", "Right of a child in need of special protection measure"),
    ]
    out = []
    for sec_num, sp, ep, heading in specs:
        ms = re.search(sp, body, re.IGNORECASE)
        if not ms:
            raise ValueError(f"Could not find CRA {sec_num} start")
        me = re.search(ep, body[ms.end():], re.IGNORECASE)
        if not me:
            raise ValueError(f"Could not find CRA {sec_num} end")
        end_idx = ms.end() + me.start()
        pg_s = page_of(joined, offset + ms.start())
        pg_e = page_of(joined, offset + end_idx)
        pg = pg_s if pg_s == pg_e else f"{pg_s}-{pg_e.replace('PDF p. ', '')}"
        txt = strip_page_markers(body[ms.start():end_idx])
        if sec_num == "s. 10":
            txt = "10. Right to freedom from discrimination " + txt
        out.append(
            {
                "provision_id": f"S06:{sec_num.replace(' ', '')}",
                "source_id": "S06",
                "instrument": "Child's Rights Act, 2003 (Cap C50 LFN 2004)",
                "legal_status": "federal_statute",
                "section_number": sec_num,
                "heading": heading,
                "text": txt,
                "page_ref": pg,
                "source_file": "data/raw/cra_2003_plac_pdf.pdf",
            }
        )
    return out


def extract_s12_ube_act(pdf_path: Path) -> list[dict]:
    pages = extract_pdf_pages(pdf_path)
    joined = join_pages(pages).replace("\xa0", " ")
    # Anchor past the Arrangement of Sections (starts on PDF p. 2 at commencement line)
    anchor = re.search(r"\[26th May,\s*2004\]", joined, re.IGNORECASE)
    if not anchor:
        raise ValueError("Could not locate commencement marker [26th May, 2004] in UBE Act 2004 PDF")
    body = joined[anchor.start():]
    offset = anchor.start()

    specs = [
        (
            "s. 1",
            r"1\.\s+Federal Government intervention",
            r"2\.\s+Right of a child",
            "Federal Government intervention for uniform and qualitative basic education",
        ),
        (
            "s. 2",
            r"2\.\s+Right of a child",
            r"3\.\s+Services in public primary",
            "Right of a child to compulsory, free universal basic education, etc.",
        ),
        (
            "s. 3",
            r"3\.\s+Services in public primary",
            r"4\.\s+Duty of a parent",
            "Services in public primary and junior secondary schools are free of charge",
        ),
        (
            "s. 4",
            r"4\.\s+Duty of a parent",
            r"5\.\s+Sections 2 and 3 not applicable",
            "Duty of a parent to ensure the education of his child",
        ),
        (
            "s. 6",
            r"6\.\s+Magistrates['’]\s*Courts to have jurisdiction",
            r"PART II",
            "Magistrates’ Courts to have jurisdiction over certain offences",
        ),
        (
            "s. 15",
            r"15\.\s+Interpretation",
            r"16\.\s+Citation",
            "Interpretation",
        ),
    ]
    out = []
    for sec_num, sp, ep, heading in specs:
        ms = re.search(sp, body, re.IGNORECASE)
        if not ms:
            raise ValueError(f"Could not find UBE Act {sec_num} start")
        me = re.search(ep, body[ms.end():], re.IGNORECASE)
        if not me:
            raise ValueError(f"Could not find UBE Act {sec_num} end")
        end_idx = ms.end() + me.start()
        pg_s = page_of(joined, offset + ms.start())
        pg_e = page_of(joined, offset + end_idx)
        pg = pg_s if pg_s == pg_e else f"{pg_s}-{pg_e.replace('PDF p. ', '')}"
        txt = strip_page_markers(body[ms.start():end_idx])
        out.append(
            {
                "provision_id": f"S12:{sec_num.replace(' ', '')}",
                "source_id": "S12",
                "instrument": "Compulsory, Free Universal Basic Education Act, 2004",
                "legal_status": "federal_statute",
                "section_number": sec_num,
                "heading": heading,
                "text": txt,
                "page_ref": pg,
                "source_file": "data/raw/ube_act_2004_pdf.pdf",
            }
        )
    return out


def extract_optional_au_adp(pdf_path: Path) -> list[dict]:
    if not pdf_path.exists():
        return []
    pages = extract_pdf_pages(pdf_path)
    joined = join_pages(pages)
    ms = re.search(r"Article\s+16\b", joined, re.IGNORECASE)
    me = re.search(r"Article\s+17\b", joined, re.IGNORECASE)
    if not (ms and me and me.start() > ms.start()):
        return []
    pg_s = page_of(joined, ms.start())
    pg_e = page_of(joined, me.start())
    pg = pg_s if pg_s == pg_e else f"{pg_s}-{pg_e.replace('PDF p. ', '')}"
    return [
        {
            "provision_id": "S10:Art.16",
            "source_id": "S10",
            "instrument": "African Disability Protocol (2018)",
            "legal_status": "binding_regional_treaty_undomesticated",
            "section_number": "Art. 16",
            "heading": "Right to Education",
            "text": strip_page_markers(joined[ms.start():me.start()]),
            "page_ref": pg,
            "source_file": "data/raw/au_adp_2018_pdf.pdf",
        }
    ]


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    records.extend(extract_s01_crpd(RAW_DIR / "un_crpd_full_pdf.pdf"))
    records.extend(extract_s03_disability_act(RAW_DIR / "disability_act_podus_html.html"))
    records.extend(extract_s04_ncpwd_regulations(RAW_DIR / "ncpwd_44_pdf.pdf"))
    records.extend(extract_s05_constitution(RAW_DIR / "constitution_fao_pdf.pdf"))
    records.extend(extract_s06_cra(RAW_DIR / "cra_2003_plac_pdf.pdf"))
    records.extend(extract_s12_ube_act(RAW_DIR / "ube_act_2004_pdf.pdf"))
    records.extend(extract_optional_au_adp(RAW_DIR / "au_adp_2018_pdf.pdf"))

    ids = [r["provision_id"] for r in records]
    dups = [k for k, v in Counter(ids).items() if v > 1]
    if dups:
        raise ValueError(f"Duplicate provision_id(s): {dups}")

    jsonl_path = PROCESSED_DIR / "federal_provisions.jsonl"
    with jsonl_path.open("w", encoding="utf-8", newline="\n") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    csv_path = PROCESSED_DIR / "federal_provisions_summary.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["provision_id", "source_id", "legal_status", "section_number", "heading", "page_ref", "char_len"])
        for rec in records:
            w.writerow([rec["provision_id"], rec["source_id"], rec["legal_status"], rec["section_number"], rec["heading"], rec["page_ref"], len(rec["text"])])

    counts = Counter(r["source_id"] for r in records)
    print(f"Wrote {len(records)} provisions to {jsonl_path}")
    print(f"Counts by source: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
