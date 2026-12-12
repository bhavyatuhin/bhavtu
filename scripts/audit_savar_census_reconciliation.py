#!/usr/bin/env python3
"""Reconcile Savar Census 2022 C01, U01 and BBS Yearbook population totals."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def integer(row: dict[str, str], key: str) -> int:
    return int(row[key])


def reconcile(
    c01_rows: list[dict[str, str]],
    u01_rows: list[dict[str, str]],
    yearbook_rows: list[dict[str, str]],
) -> dict[str, Any]:
    errors: list[str] = []
    unions = [row for row in c01_rows if row["level"] == "union"]
    wards = [row for row in c01_rows if row["level"] == "ward"]
    paurashavas = [row for row in c01_rows if row["level"] == "paurashava"]
    cantonments = [row for row in c01_rows if row["level"] == "cantonment"]
    upazilas = [row for row in c01_rows if row["level"] == "upazila"]
    if len(unions) != 12:
        errors.append(f"expected 12 Savar union rows, found {len(unions)}")
    if len(wards) != 9:
        errors.append(f"expected 9 Savar Paurashava ward rows, found {len(wards)}")
    if len(paurashavas) != 1 or len(cantonments) != 1 or len(upazilas) != 1:
        errors.append("expected one Paurashava, one cantonment and one Upazila aggregate")
    if len(yearbook_rows) != 1:
        errors.append(f"expected one BBS Yearbook Paurashava row, found {len(yearbook_rows)}")

    def total(rows: list[dict[str, str]], field: str) -> int:
        return sum(integer(row, field) for row in rows)

    c01_union_population = total(unions, "population_total_incl_floating")
    c01_union_hijra = total(unions, "population_hijra")
    u01_union_population = total(u01_rows, "population_male_female_total_excluding_hijra")
    c01_upazila = integer(upazilas[0], "population_total_incl_floating") if upazilas else 0
    component_sum = (
        c01_union_population
        + (integer(paurashavas[0], "population_total_incl_floating") if paurashavas else 0)
        + (integer(cantonments[0], "population_total_incl_floating") if cantonments else 0)
    )
    if c01_union_population - u01_union_population != c01_union_hijra:
        errors.append("C01 minus U01 union population must equal the C01 union hijra total")
    if component_sum != c01_upazila:
        errors.append("12 unions + Paurashava + cantonment must equal the C01 Upazila total")
    if paurashavas and wards:
        for field in (
            "households_total_excl_floating",
            "population_total_incl_floating",
            "population_male",
            "population_female",
            "population_hijra",
        ):
            if total(wards, field) != integer(paurashavas[0], field):
                errors.append(f"sum of nine ward {field} values must equal Paurashava total")
    if yearbook_rows and paurashavas:
        yearbook = yearbook_rows[0]
        c01 = paurashavas[0]
        if integer(yearbook, "population_total") != (
            integer(yearbook, "male") + integer(yearbook, "female")
        ):
            errors.append("Yearbook population total must equal its male + female values")
        if (
            integer(c01, "population_total_incl_floating")
            - integer(yearbook, "population_total")
            != integer(c01, "population_hijra")
        ):
            errors.append("C01 versus Yearbook population difference must equal C01 hijra count")
        if (
            integer(yearbook, "households_total")
            - integer(c01, "households_total_excl_floating")
            != 75
        ):
            errors.append("expected the documented 75-household source discrepancy")

    return {
        "schema_version": 1,
        "audit_type": "savar_census_2022_source_reconciliation",
        "status": "pass" if not errors else "fail",
        "c01_union_population_including_hijra": c01_union_population,
        "u01_union_population_from_age_sex_bands": u01_union_population,
        "c01_union_hijra_total": c01_union_hijra,
        "c01_minus_u01_union_difference_explained_by_hijra": (
            c01_union_population - u01_union_population == c01_union_hijra
        ),
        "c01_upazila_population": c01_upazila,
        "c01_components_population": component_sum,
        "c01_component_sum_matches_upazila": component_sum == c01_upazila,
        "c01_paurashava_population": (
            integer(paurashavas[0], "population_total_incl_floating") if paurashavas else None
        ),
        "bbs_yearbook_paurashava_population": (
            integer(yearbook_rows[0], "population_total") if yearbook_rows else None
        ),
        "paurashava_population_difference_explained_by_hijra": (
            bool(paurashavas and yearbook_rows)
            and integer(paurashavas[0], "population_total_incl_floating")
            - integer(yearbook_rows[0], "population_total")
            == integer(paurashavas[0], "population_hijra")
        ),
        "paurashava_household_difference_yearbook_minus_c01": (
            integer(yearbook_rows[0], "households_total")
            - integer(paurashavas[0], "households_total_excl_floating")
            if yearbook_rows and paurashavas
            else None
        ),
        "errors": errors,
        "limitations": [
            (
                "C01 and U01 rows are Wikimedia Commons structured mirrors, "
                "not the original BBS files."
            ),
            (
                "The BBS Yearbook is an official publication; its 75-household "
                "difference from C01 is unresolved."
            ),
            (
                "No 2022 administrative polygons have been overlaid with "
                "the project-defined Savar circle."
            ),
            (
                "These administrative totals are not a census-to-WorldPop "
                "validation for the project circle."
            ),
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--c01-csv", type=Path, required=True)
    parser.add_argument("--u01-csv", type=Path, required=True)
    parser.add_argument("--yearbook-csv", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = reconcile(
        read_csv(args.c01_csv),
        read_csv(args.u01_csv),
        read_csv(args.yearbook_csv),
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": result["status"], "errors": result["errors"]}, indent=2))
    if result["status"] != "pass":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
