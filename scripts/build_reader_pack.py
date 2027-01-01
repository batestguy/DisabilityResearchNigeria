"""Create blank, unranked templates. Never store completed reviews here."""
import csv
import json
from pathlib import Path

import retrieval_baseline as base


def write_pack(folder):
    folder.mkdir(exist_ok=True, parents=True)
    records = [json.loads(line) for line in base.JSONL_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    queries = [q["id"] for q in base.QUERIES]
    keys = ["provision_id", "instrument", "section_number", "page_ref", "heading", "text"]
    with (folder / "screening.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(keys + queries + ["reasons_and_pinpoints"])
        for doc in base.load_domestic_corpus():
            writer.writerow([doc[key] for key in keys] + [""] * (len(queries) + 1))
    with (folder / "questions.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "query"])
        writer.writerows((q["id"], q["query"]) for q in base.QUERIES)
    with (folder / "duties.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["layer", "treaty_id", "treaty_text", "setting_and_group", "domestic_ids",
                         "quotation", "actor_trigger_action_limits", "rating", "reason", "remedy", "uncertainty"])
        for layer in ("A", "B"):
            for doc in records:
                if doc["provision_id"].startswith("S01:Art.24(2)("):
                    writer.writerow([layer, doc["provision_id"], doc["text"]] + [""] * 8)


if __name__ == "__main__":
    write_pack(base.REPO_ROOT / "Paper" / "reader_pack")
