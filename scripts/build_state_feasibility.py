"""Build PhD 37-state feasibility table from Curb Cut PUBLIC aggregates only.

Run command (from repository root):
    python scripts/build_state_feasibility.py

Strict data-governance rule:
    Reads ONLY from public aggregates, published report tables, and CC BY 4.0
    covariates under --curbcut-public-dir (default: D:\\Curb Cut Disability\\data\\public).
    Explicitly refuses any path containing 'restricted'.

Outputs:
    - data/processed/state_feasibility.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_CSV = REPO_ROOT / "data" / "processed" / "state_feasibility.csv"

# Geopolitical zones (standard 6-zone Nigerian classification; FCT placed in North Central)
ZONE_BY_STATE = {
    "Benue": "North Central", "Federal Capital Territory": "North Central", "Kogi": "North Central",
    "Kwara": "North Central", "Nasarawa": "North Central", "Niger": "North Central",
    "Plateau": "North Central",
    "Adamawa": "North East", "Bauchi": "North East", "Borno": "North East",
    "Gombe": "North East", "Taraba": "North East", "Yobe": "North East",
    "Jigawa": "North West", "Kaduna": "North West", "Kano": "North West",
    "Katsina": "North West", "Kebbi": "North West", "Sokoto": "North West",
    "Zamfara": "North West",
    "Abia": "South East", "Anambra": "South East", "Ebonyi": "South East",
    "Enugu": "South East", "Imo": "South East",
    "Akwa Ibom": "South South", "Bayelsa": "South South", "Cross River": "South South",
    "Delta": "South South", "Edo": "South South", "Rivers": "South South",
    "Ekiti": "South West", "Lagos": "South West", "Ogun": "South West",
    "Ondo": "South West", "Osun": "South West", "Oyo": "South West",
}

# Secondary 2026 civil-society tracker list (FIJ NG / IFA / CCD reporting 11 states
# not yet domesticated as of 2026). ALL entries must be verified against primary
# state gazettes before final case selection.
NOT_YET_DOMESTICATED_SECONDARY = {
    "Akwa Ibom", "Bayelsa", "Borno", "Delta", "Ebonyi",
    "Katsina", "Kebbi", "Ogun", "Rivers", "Taraba", "Yobe",
}

# Early/notable state disability law enactment years reported in secondary sources.
# Marked explicitly for primary state gazette verification.
SECONDARY_LAW_YEAR_NOTES = {
    "Plateau": "Pre-2019 (2005 cited; verify gazette)",
    "Lagos": "Pre-2019 (2010/2011 cited; verify gazette)",
    "Bauchi": "Pre-2019 (2010/2013 cited; verify gazette)",
    "Kwara": "Pre-2019 (2016 cited; verify gazette)",
    "Oyo": "Pre-2019 (2017, amended 2022 cited; verify gazette)",
    "Anambra": "Pre-2019 (2018 cited; verify gazette)",
    "Kano": "Pre-2019 (2018, amended 2020 cited; verify gazette)",
    "Kogi": "Post-2019 (2019 cited; verify gazette)",
    "Ekiti": "Post-2019 (2020 cited; verify gazette)",
    "Kaduna": "Post-2019 (2021 cited; verify gazette)",
    "Enugu": "Post-2019 (2023 cited; verify gazette)",
    "Osun": "Post-2019 (2024 cited; verify gazette)",
}

FR395_ALIASES = {
    "FCT-Abuja": "Federal Capital Territory",
    "FCT Abuja": "Federal Capital Territory",
    "Nassarawa": "Nasarawa",
}


def guard_public_only(pub_dir: Path) -> None:
    parts_lower = [p.lower() for p in pub_dir.resolve().parts]
    if "restricted" in parts_lower:
        raise ValueError(f"Refusing to read restricted path: {pub_dir}")
    if not pub_dir.exists():
        raise FileNotFoundError(f"Public Curb Cut folder not found: {pub_dir}")


def build_table(pub_dir: Path) -> pd.DataFrame:
    guard_public_only(pub_dir)
    dhs_path = pub_dir / "aggregates" / "dhs2024_state.csv"
    cov_path = pub_dir / "covariates" / "state_covariates.csv"
    fr_path = pub_dir / "ndhs_report" / "fr395_table14_2.csv"

    dhs = pd.read_csv(dhs_path)
    child = dhs[
        (dhs["measure"] == "disability3")
        & (dhs["age_group"] == "5-17")
        & (dhs["sex"] == "all")
        & (dhs["breakdown"] == "all")
    ].copy()
    child = child.rename(
        columns={
            "geography": "state_code",
            "estimate": "dhs2024_child_5_17_est",
            "ci_low": "dhs2024_child_5_17_ci_low",
            "ci_high": "dhs2024_child_5_17_ci_high",
            "n_unweighted": "dhs2024_child_5_17_n",
            "precision_flag": "dhs2024_child_5_17_flag",
        }
    )[
        [
            "state_code",
            "dhs2024_child_5_17_est",
            "dhs2024_child_5_17_ci_low",
            "dhs2024_child_5_17_ci_high",
            "dhs2024_child_5_17_n",
            "dhs2024_child_5_17_flag",
        ]
    ]

    cov = pd.read_csv(cov_path)[
        ["state", "state_code", "c3_mpi_headcount", "c4_female_literacy", "c2_urban_share", "population_2023"]
    ].rename(
        columns={
            "c3_mpi_headcount": "mpi_headcount_2022",
            "c4_female_literacy": "female_literacy_2021",
            "c2_urban_share": "urban_share_2020",
        }
    )

    fr = pd.read_csv(fr_path)
    fr = fr[~fr["state"].astype(str).str.contains(r"zone:|residence:|wealth:|Total", case=False, na=False)].copy()
    fr["state_norm"] = fr["state"].astype(str).str.strip().replace(FR395_ALIASES)
    fr_w = fr[fr["sex"] == "female"][["state_norm", "a_lot_or_cannot"]].rename(
        columns={"state_norm": "state", "a_lot_or_cannot": "ndhs2024_women15plus_alot_pct"}
    )
    fr_m = fr[fr["sex"] == "male"][["state_norm", "a_lot_or_cannot"]].rename(
        columns={"state_norm": "state", "a_lot_or_cannot": "ndhs2024_men15plus_alot_pct"}
    )

    df = cov.merge(child, on="state_code", how="left")
    df = df.merge(fr_w, on="state", how="left")
    df = df.merge(fr_m, on="state", how="left")
    df["zone"] = df["state"].map(ZONE_BY_STATE)
    df["domestication_status_secondary"] = df["state"].apply(
        lambda s: "Not yet domesticated (secondary tracker)"
        if s in NOT_YET_DOMESTICATED_SECONDARY
        else "Domesticated (secondary tracker)"
    )
    df["known_early_law_note"] = df["state"].apply(
        lambda s: "Not yet domesticated per 2026 tracker; verify state assembly status"
        if s in NOT_YET_DOMESTICATED_SECONDARY
        else SECONDARY_LAW_YEAR_NOTES.get(s, "Verify enactment year in state gazette")
    )
    df["source_caveat"] = "Public Curb Cut aggregates/report + secondary law tracker (no restricted microdata used)"

    cols = [
        "state", "state_code", "zone",
        "dhs2024_child_5_17_est", "dhs2024_child_5_17_ci_low", "dhs2024_child_5_17_ci_high",
        "dhs2024_child_5_17_n", "dhs2024_child_5_17_flag",
        "ndhs2024_women15plus_alot_pct", "ndhs2024_men15plus_alot_pct",
        "mpi_headcount_2022", "female_literacy_2021", "urban_share_2020", "population_2023",
        "domestication_status_secondary", "known_early_law_note", "source_caveat",
    ]
    df = df[cols].sort_values("state").reset_index(drop=True)
    if len(df) != 37:
        raise ValueError(f"Expected 37 state/FCT rows, got {len(df)}")
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 37-state feasibility CSV from Curb Cut public data only.")
    parser.add_argument(
        "--curbcut-public-dir",
        type=Path,
        default=Path(r"D:\Curb Cut Disability\data\public"),
        help="Path to Curb Cut data/public directory (never restricted).",
    )
    args = parser.parse_args()
    df = build_table(args.curbcut_public_dir)
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_CSV, index=False, encoding="utf-8", quoting=csv.QUOTE_MINIMAL)
    flags = df["dhs2024_child_5_17_flag"].value_counts().to_dict()
    dom = df["domestication_status_secondary"].value_counts().to_dict()
    print(f"Wrote {OUT_CSV} ({len(df)} rows)")
    print(f"Child 5-17 precision flags: {flags}")
    print(f"Secondary domestication status: {dom}")
    print(f"Null check (FR395 women/men): {df['ndhs2024_women15plus_alot_pct'].isna().sum()} / {df['ndhs2024_men15plus_alot_pct'].isna().sum()}")


if __name__ == "__main__":
    main()
