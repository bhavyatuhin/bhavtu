#!/usr/bin/env python3
"""Audit the Savar N5 event-proxy to RHD chainage evidence crosswalk.

This is a proximity and coverage audit only. It does not assign an event chainage,
validate the OSM carriageway, or infer event-time road passability.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CROSSWALK = ROOT / "data/validation/savar_n5_event_chainage_crosswalk.csv"
IRI_CANDIDATES = ROOT / "data/validation/savar_rhd_n5_2025_26_iri_candidate_sections.csv"


def audit_rows(
    crosswalk_rows: list[dict[str, str]],
    iri_rows: list[dict[str, str]],
) -> dict[str, Any]:
    errors: list[str] = []
    if len(crosswalk_rows) != 1:
        errors.append("crosswalk must contain exactly one Savar N5 event-proxy record")
    row = crosswalk_rows[0] if crosswalk_rows else {}
    if row.get("study_id") != "savar" or row.get("road_no") != "N5":
        errors.append("crosswalk record must identify Savar N5")
    if row.get("event_id") != "SAV-FLOOD-2023-001":
        errors.append("crosswalk must reference the documented Savar 2023 event")
    if row.get("event_location_role") != "media-landmark proxy; not event GPS":
        errors.append("event location must remain explicitly a media-landmark proxy")
    if row.get("chainage_assignment_status") != "nearest_reference_only_not_assigned":
        errors.append("the nearest LRP must not be promoted to an exact event chainage")

    nearest_chainage: float | None = None
    lrp_distance: float | None = None
    osm_distance: float | None = None
    try:
        nearest_chainage = float(row["nearest_lrp_chainage_km"])
        lrp_distance = float(row["proxy_to_nearest_lrp_distance_m"])
        osm_distance = float(row["proxy_to_osm_edge_distance_m"])
    except (KeyError, TypeError, ValueError):
        errors.append("crosswalk chainage and proximity values must be numeric")

    if row.get("nearest_lrp_id") != "LRP014e":
        errors.append("nearest RHD reference must remain LRP014e")
    if nearest_chainage is not None and not 14.0 <= nearest_chainage <= 14.4:
        errors.append("nearest LRP context is outside the expected 14 km reference window")
    if lrp_distance is not None and not 0 <= lrp_distance <= 250:
        errors.append("RHD LRP proximity is outside the documented review tolerance")
    if osm_distance is not None and not 0 <= osm_distance <= 250:
        errors.append("OSM N5 edge proximity is outside the documented review tolerance")

    overlaps: list[dict[str, Any]] = []
    for candidate in iri_rows:
        if candidate.get("study_id") != "savar" or candidate.get("road_no") != "N5":
            continue
        try:
            start = float(candidate["chainage_start_km"])
            end = float(candidate["chainage_end_km"])
        except (KeyError, TypeError, ValueError):
            errors.append("Savar N5 IRI candidate has invalid chainage bounds")
            continue
        if nearest_chainage is not None and start <= nearest_chainage <= end:
            overlaps.append({"start_km": start, "end_km": end})
    if overlaps:
        errors.append("an IRI candidate now overlaps the nearest LRP context; review crosswalk")
    if row.get("iri_section_overlap") != "none":
        errors.append("crosswalk must state that listed IRI sections do not overlap this context")
    if not row.get("rhd_lrp_source_url", "").startswith("https://"):
        errors.append("official RHD LRP source URL is required")
    if not row.get("rhd_iri_source_url", "").startswith("https://"):
        errors.append("official RHD IRI report URL is required")
    if not row.get("limitations"):
        errors.append("crosswalk limitations must be explicit")

    iri_count = sum(
        1
        for item in iri_rows
        if item.get("study_id") == "savar" and item.get("road_no") == "N5"
    )
    return {
        "status": "fail" if errors else "pass",
        "record_count": len(crosswalk_rows),
        "nearest_lrp_chainage_context_km": nearest_chainage,
        "proxy_to_nearest_lrp_distance_m": lrp_distance,
        "proxy_to_osm_n5_edge_distance_m": osm_distance,
        "iri_candidate_section_count": iri_count,
        "iri_sections_covering_nearest_lrp_context": overlaps,
        "errors": errors,
        "limitations": [
            "The reported location is a mapped media-landmark proxy, not surveyed event GPS.",
            "Nearest-LRP chainage is contextual only; no exact event chainage is assigned.",
            "OSM edge proximity does not establish carriageway identity or positional accuracy.",
            "RHD IRI maintenance records do not measure flood-time passability.",
        ],
    }


def run_audit(
    crosswalk_path: Path = CROSSWALK,
    iri_path: Path = IRI_CANDIDATES,
) -> dict[str, Any]:
    with crosswalk_path.open(encoding="utf-8", newline="") as stream:
        crosswalk_rows = list(csv.DictReader(stream))
    with iri_path.open(encoding="utf-8", newline="") as stream:
        iri_rows = list(csv.DictReader(stream))
    return audit_rows(crosswalk_rows, iri_rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run_audit()
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 1 if report["status"] == "fail" else 0


if __name__ == "__main__":
    raise SystemExit(main())
