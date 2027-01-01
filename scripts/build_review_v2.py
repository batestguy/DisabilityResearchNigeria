"""Generate independent blank forms from the expanded index, outside completed reviews."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"
DEST = ROOT / "Paper/reader_v2"
LEVELS = ("primary", "junior_secondary", "senior_secondary")
LAYERS = ("A", "B", "B_without_S06")


def write(folder, filename, fields, rows):
    with (folder / filename).open("w", encoding="utf-8-sig", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=fields.split(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def build(folder=DEST):
    folder.mkdir(parents=True, exist_ok=True)
    docs = [json.loads(s) for s in (DATA / "federal_provisions_v2.jsonl").read_text(encoding="utf8").splitlines() if s.strip()]
    treaty = {d["provision_id"]: d["text"] for d in map(json.loads, (DATA / "federal_provisions.jsonl").read_text(encoding="utf8").splitlines())}
    if len(set(d["provision_id"] for d in docs)) != len(docs) or any(d["source_id"] not in {"S03","S04","S05","S06","S12"} for d in docs):
        raise ValueError("Expected unique domestic provisions")
    units = [dict(unit_id=f"{a}_{l}", layer=a, level=l, sector="public") for a in LAYERS for l in LEVELS]
    base = "unit_id layer level sector reader_code date version prior_exposure jurisdiction"
    write(folder, "01_combined.csv", base + " integration provisions quotations authority progressive_condition contribution narrow_support narrower_rating narrower_reason broader_rating broader_reason contrary_text uncertainty", units)
    duties = []
    for unit in units:
        for letter in "abcde":
            key = f"S01:Art.24(2)({letter})"
            duties.append(dict(unit, treaty_id=key, treaty_text=treaty[key]))
    write(folder, "02_duties.csv", base + " treaty_id treaty_text domestic_ids quotation element_findings actor trigger action exception interpretation coverage contrary_text completeness rating rationale remedy review_deadline relief unresolved", duties)
    with (ROOT / "Paper/reader_pack/questions.csv").open(encoding="utf-8-sig", newline="") as f:
        queries = list(csv.DictReader(f))
    write(folder, "03_queries.csv", "id query", queries)
    keys = "provision_id instrument section_number heading page_ref text"
    write(folder, "04_screening.csv", keys + " " + " ".join(q["id"] for q in queries) + " reasons_and_pinpoints",
          [{k:d[k] for k in keys.split()} for d in docs])
    write(folder, "05_resolution.csv", "task unit_or_provision query_or_duty initial_1 initial_2 agreed evidence final_decision reason dissent unresolved date", [])


if __name__ == "__main__":
    build()
