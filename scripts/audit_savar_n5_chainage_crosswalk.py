#!/usr/bin/env python3
"""Cross-check the Savar N5 event proxy against official RHD linear reference points.

This is a spatial consistency audit. It does not locate a surveyed event, infer
flood extent, or transfer pavement condition between chainage sections.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/validation/savar_n5_lrp_event_crosswalk.csv"
DEFAULT_OUTPUT = ROOT / "data/processed/savar_n5_chainage_crosswalk"


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius_m = 6_371_000.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)
    a = (
        math.sin(d_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    )
    return 2 * radius_m * math.asin(math.sqrt(a))


def audit_rows(rows: list[dict[str, str]]) -> dict[str, Any]:
    if len(rows) < 3:
        raise ValueError("At least three nearby RHD LRP records are required.")
    first = rows[0]
    event_lat = float(first["event_reference_latitude"])
    event_lon = float(first["event_reference_longitude"])
    iri_start = float(first["iri_section_start_km"])
    iri_end = float(first["iri_section_end_km"])
    if iri_start >= iri_end:
        raise ValueError("IRI section start must be less than its end.")
    calculated = []
    for row in rows:
        if row["source_authority"] != "Roads and Highways Department Bangladesh":
            raise ValueError("LRP rows must retain the issuing authority.")
        if row["event_reference_latitude"] != first["event_reference_latitude"] or row[
            "event_reference_longitude"
        ] != first["event_reference_longitude"]:
            raise ValueError("All rows must use the same event-road proxy coordinate.")
        chainage = float(row["chainage_km"])
        distance = haversine_m(
            event_lat, event_lon, float(row["latitude"]), float(row["longitude"])
        )
        calculated.append(
            {
                "lrp_id": row["lrp_id"],
                "description": row["description"],
                "chainage_km": chainage,
                "distance_to_event_proxy_m": round(distance, 2),
            }
        )
    nearest = min(calculated, key=lambda item: item["distance_to_event_proxy_m"])
    in_iri_section = iri_start <= nearest["chainage_km"] <= iri_end
    difference = round(iri_start - nearest["chainage_km"], 3)
    return {
        "schema_version": 1,
        "audit_type": "savar_n5_rhd_lrp_event_chainage_crosscheck",
        "status": "pass",
        "event_reference": {
            "latitude": event_lat,
            "longitude": event_lon,
            "role": "media-landmark-derived nearest mapped N5 road point; not surveyed event GPS",
        },
        "nearest_rhd_lrp": nearest,
        "rhd_iri_section": {
            "start_chainage_km": iri_start,
            "end_chainage_km": iri_end,
            "nearest_lrp_inside_section": in_iri_section,
            "chainage_gap_from_nearest_lrp_to_section_start_km": difference,
            "attribution_result": (
                "spatially_consistent_with_iri_section"
                if in_iri_section
                else "NOT_SPATIALLY_MATCHED_TO_CITED_IRI_SECTION"
            ),
        },
        "nearby_lrp_records": calculated,
        "limitations": [
            "The event location is a media-landmark proxy, not surveyed event GPS.",
            "An LRP point is a linear-reference marker, not a surveyed flood point.",
            "The selected LRP records are a local subset, not the complete RHD LRP inventory.",
            "The IRI section is an annual pavement-roughness/maintenance record, "
            "not flood-time passability.",
            "No IRI value may be assigned to the event location until chainage, "
            "carriageway and section alignment are verified.",
        ],
    }


def run_audit(input_path: Path = INPUT) -> dict[str, Any]:
    with input_path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    return audit_rows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=INPUT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    result = run_audit(args.input)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "savar_n5_chainage_crosswalk.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    summary = {
        "status": result["status"],
        "nearest_lrp": result["nearest_rhd_lrp"],
        "iri_attribution_result": result["rhd_iri_section"]["attribution_result"],
        "chainage_gap_km": result["rhd_iri_section"][
            "chainage_gap_from_nearest_lrp_to_section_start_km"
        ],
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
