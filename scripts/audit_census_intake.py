#!/usr/bin/env python3
"""Audit provenance and arithmetic of remote census intake tables.

This does not spatially match administrative units to project circles or promote
a third-party transcription to an official census extract.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

SAVAR_FIELDS = {
    "admin_name",
    "bbs_geocode",
    "households_total_except_floating",
    "population_male_female_total_excluding_hijra",
    "population_male",
    "population_female",
    "age_0_4_total",
    "age_5_9_total",
    "age_10_14_total",
    "age_15_17_total",
    "age_18_plus_total",
    "census_year",
    "source_status",
    "spatial_crosswalk_status",
    "admin_level",
    "study_id",
}
BHAYLI_FIELDS = {
    "admin_name",
    "full_census_location_code",
    "households_total",
    "population_total",
    "population_male",
    "population_female",
    "source_class",
    "primary_workbook_status",
    "acceptance_status",
}
EXPECTED_BHAYLI_CODE = "24 486 03898 802596 0026"


def _read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _integer(row: dict[str, str], field: str, errors: list[str], label: str) -> int:
    try:
        value = int(row[field])
    except (KeyError, TypeError, ValueError):
        errors.append(f"{label}: {field} must be an integer")
        return 0
    if value < 0:
        errors.append(f"{label}: {field} cannot be negative")
    return value


def audit_census_intake(
    savar_rows: list[dict[str, str]],
    bhayli_rows: list[dict[str, str]],
    official_bhayli_crosswalk_rows: list[dict[str, str]],
) -> dict[str, Any]:
    errors: list[str] = []
    if len(savar_rows) != 12:
        errors.append(
            f"expected 12 Savar union rows in this partial intake; found {len(savar_rows)}"
        )
    geocodes: set[str] = set()
    savar_population = 0
    savar_households = 0
    for index, row in enumerate(savar_rows, start=1):
        label = f"Savar row {index}"
        missing = sorted(SAVAR_FIELDS - set(row))
        if missing:
            errors.append(f"{label}: missing columns {missing}")
            continue
        if row["study_id"] != "savar" or row["admin_level"] != "union":
            errors.append(f"{label}: only Savar union rows are accepted in this intake")
        if row["census_year"] != "2022":
            errors.append(f"{label}: census_year must be 2022")
        if row["source_status"] != "structured_mirror_not_official_file_archived":
            errors.append(f"{label}: source must remain explicitly marked as a non-primary mirror")
        if row["spatial_crosswalk_status"] != "not_matched_to_project_circle":
            errors.append(f"{label}: project-circle crosswalk must remain unmatched")
        code = row["bbs_geocode"].strip()
        if not code or code in geocodes:
            errors.append(f"{label}: BBS geocode must be non-empty and unique")
        geocodes.add(code)
        population = _integer(row, "population_male_female_total_excluding_hijra", errors, label)
        male = _integer(row, "population_male", errors, label)
        female = _integer(row, "population_female", errors, label)
        households = _integer(row, "households_total_except_floating", errors, label)
        age_fields = (
            "age_0_4_total",
            "age_5_9_total",
            "age_10_14_total",
            "age_15_17_total",
            "age_18_plus_total",
        )
        age_total = sum(_integer(row, field, errors, label) for field in age_fields)
        if male + female != population:
            errors.append(f"{label}: male + female must equal population_total")
        if age_total != population:
            errors.append(f"{label}: age-band totals must equal population_total")
        savar_population += population
        savar_households += households

    if len(bhayli_rows) != 1:
        errors.append(f"expected exactly one Bhayli secondary lead; found {len(bhayli_rows)}")
    for index, row in enumerate(bhayli_rows, start=1):
        label = f"Bhayli secondary row {index}"
        missing = sorted(BHAYLI_FIELDS - set(row))
        if missing:
            errors.append(f"{label}: missing columns {missing}")
            continue
        if row["full_census_location_code"] != EXPECTED_BHAYLI_CODE:
            errors.append(f"{label}: census location code does not match the official catalog")
        if row["source_class"] != "secondary_census_transcription":
            errors.append(f"{label}: source must remain classified as a secondary transcription")
        if row["primary_workbook_status"] != "official_ORGI_workbook_not_downloaded":
            errors.append(f"{label}: official workbook must remain marked not downloaded")
        if row["acceptance_status"] != "lead_only_not_accepted_as_primary_census_extract":
            errors.append(f"{label}: secondary values cannot be promoted to primary census data")

    if len(official_bhayli_crosswalk_rows) != 1:
        errors.append("official Bhayli crosswalk must contain exactly one catalog identity row")
    elif any(
        official_bhayli_crosswalk_rows[0].get(field, "").strip()
        for field in ("households", "population_total", "population_male", "population_female")
    ):
        errors.append(
            "official Bhayli crosswalk must keep numeric fields blank until workbook extraction"
        )
    elif official_bhayli_crosswalk_rows[0].get("workbook_archived", "").casefold() != "false":
        errors.append("official Bhayli crosswalk must not claim the workbook is archived")

    return {
        "schema_version": 1,
        "audit_type": "remote_census_intake_integrity",
        "status": "pass" if not errors else "fail",
        "savar_union_record_count": len(savar_rows),
        "savar_partial_union_population_sum": savar_population,
        "savar_partial_union_households_sum": savar_households,
        "savar_sum_scope": (
            "Sum of 12 union rows only; not complete Savar Upazila, not Paurashava/ward total, "
            "and not the project-circle population."
        ),
        "bhayli_secondary_lead_count": len(bhayli_rows),
        "bhayli_primary_official_population_accepted": False,
        "project_circle_spatial_crosswalk_complete": False,
        "errors": errors,
        "limitations": [
            (
                "Savar U01 values are transcribed from a Wikimedia Commons structured mirror; "
                "the official BBS workbook/table file is not archived."
            ),
            (
                "The 12 union rows do not include Savar Paurashava/ward units and cannot be "
                "called a complete upazila total."
            ),
            (
                "No compatible 2022 administrative polygons have been acquired or overlaid "
                "with the Savar project circle."
            ),
            (
                "Bhayli 2011 population/household values are secondary transcription leads "
                "pending the official ORGI workbook."
            ),
            (
                "The Bhayli Ward 26 geography is not interchangeable with the project-defined "
                "Bhayli circle or TP-3/TP-4."
            ),
            (
                "No WorldPop comparison is calculated until matching official boundary "
                "geometry and accepted population fields are available."
            ),
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--savar-csv", type=Path, required=True)
    parser.add_argument("--bhayli-secondary-csv", type=Path, required=True)
    parser.add_argument("--bhayli-official-crosswalk-csv", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit_census_intake(
        _read(args.savar_csv),
        _read(args.bhayli_secondary_csv),
        _read(args.bhayli_official_crosswalk_csv),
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
