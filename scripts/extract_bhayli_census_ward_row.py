#!/usr/bin/env python3
"""Extract the official Census of India Bhayli (OG) Ward 26 PCA row.

The extractor fails closed unless exactly one row matches the catalogue's
published geographic identifiers. It preserves source headers and raw cell
values; it does not silently equate Ward 26 with the project study circle.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any

CATALOGUE_ID = "6677"
RESOURCE_ID = "9754"
WARD_NAME = "Bhayli (OG)"
WARD_NUMBER = "0026"
TOWN_CODE = "802596"


def _normalise(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip().casefold()


def find_bhayli_ward_rows(workbook: Any) -> list[dict[str, Any]]:
    """Return rows matching all three catalogue identifiers, without guessing."""
    matches: list[dict[str, Any]] = []
    for sheet in workbook.worksheets:
        for row_number, cells in enumerate(sheet.iter_rows(values_only=True), start=1):
            values = ["" if value is None else str(value).strip() for value in cells]
            combined = " ".join(_normalise(value) for value in values)
            has_name = "bhayli (og)" in combined or "bhayli og" in combined
            has_ward = bool(re.search(r"(?:ward\s*no\.?\s*)?0*26\b", combined))
            has_code = bool(re.search(r"(?<!\d)802596(?!\d)", combined))
            if has_name and has_ward and has_code:
                matches.append(
                    {
                        "sheet": sheet.title,
                        "row_number": row_number,
                        "values": values,
                    }
                )
    return matches


def find_header_row(sheet: Any, data_row_number: int) -> int:
    """Find the unique PCA column header by its official field names."""
    required = {"Name", "Level", "TRU", "No_HH", "TOT_P", "TOT_M", "TOT_F"}
    matches: list[int] = []
    for row_number in range(1, data_row_number):
        values = next(sheet.iter_rows(min_row=row_number, max_row=row_number, values_only=True))
        headers = {
            str(value).strip()
            for value in values
            if value is not None and str(value).strip()
        }
        if required.issubset(headers):
            matches.append(row_number)
    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one official PCA header row before the Bhayli record; "
            f"found {len(matches)}."
        )
    return matches[0]


def extract_population_values(headers: list[Any], row_values: list[Any]) -> dict[str, int]:
    """Interpret only the four named PCA household/population columns."""
    positions = {str(value).strip(): index for index, value in enumerate(headers)}
    required = {"No_HH", "TOT_P", "TOT_M", "TOT_F"}
    missing = sorted(required - set(positions))
    if missing:
        raise ValueError(f"Official PCA row is missing required population headers: {missing}")
    extracted: dict[str, int] = {}
    field_map = {
        "No_HH": "households_total",
        "TOT_P": "population_total",
        "TOT_M": "population_male",
        "TOT_F": "population_female",
    }
    for source_header, output_field in field_map.items():
        raw = row_values[positions[source_header]]
        try:
            value = int(raw)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{source_header} must contain a non-negative integer") from exc
        if value < 0:
            raise ValueError(f"{source_header} must contain a non-negative integer")
        extracted[output_field] = value
    if (
        extracted["population_male"] + extracted["population_female"]
        != extracted["population_total"]
    ):
        raise ValueError("PCA male and female totals do not sum to total population")
    return extracted


def extract_workbook(workbook_path: Path, output_csv: Path, output_json: Path) -> dict[str, Any]:
    try:
        from openpyxl import load_workbook
    except ImportError as exc:
        raise RuntimeError("Install openpyxl to inspect the official XLSX workbook.") from exc

    workbook = load_workbook(workbook_path, read_only=True, data_only=True)
    try:
        matches = find_bhayli_ward_rows(workbook)
        if len(matches) != 1:
            raise ValueError(
                f"Expected exactly one Bhayli Ward 26 row matching name, ward and town "
                f"code; found {len(matches)}. No output was written."
            )
        match = matches[0]
        sheet = workbook[match["sheet"]]
        header_row = find_header_row(sheet, match["row_number"])

        headers = list(
            next(
                sheet.iter_rows(
                    min_row=header_row,
                    max_row=header_row,
                    values_only=True,
                )
            )
        )
        row_values = match["values"]
        population_extract = extract_population_values(headers, row_values)
        output_csv.parent.mkdir(parents=True, exist_ok=True)
        with output_csv.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["source_column", "source_header", "raw_value"])
            for index, value in enumerate(row_values):
                if value != "":
                    header = headers[index] if index < len(headers) else None
                    writer.writerow([index + 1, header or "", value])

        result = {
            "status": "unique_catalogue_row_extracted",
            "source_catalogue_id": CATALOGUE_ID,
            "source_resource_id": RESOURCE_ID,
            "administrative_unit": WARD_NAME,
            "ward_number": WARD_NUMBER,
            "town_code": TOWN_CODE,
            "sheet": match["sheet"],
            "row_number": match["row_number"],
            "header_row_number": header_row,
            "raw_row_values_preserved": True,
            "population_field_interpretation": (
                "No_HH=households; TOT_P=total; TOT_M=male; TOT_F=female; "
                "exact workbook headers preserved"
            ),
            "population_extract": population_extract,
            "population_arithmetic_check": "male_plus_female_equals_total",
            "spatial_equivalence_to_project_circle": "not_established",
            "source_workbook": workbook_path.name,
            "limitations": [
                "A unique row match establishes source-row identity only.",
                (
                    "Only named household and sex-total PCA columns are interpreted; "
                    "other fields remain raw."
                ),
                (
                    "Ward 26 is an administrative unit; no ward-to-study-circle "
                    "spatial crosswalk is implied."
                ),
                "The source is the 2011 Census and is not a current population estimate.",
            ],
        }
        output_json.parent.mkdir(parents=True, exist_ok=True)
        output_json.write_text(
            json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        return result
    finally:
        workbook.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, required=True)
    parser.add_argument("--output-csv", type=Path, required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    args = parser.parse_args()
    result = extract_workbook(args.workbook, args.output_csv, args.output_json)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
