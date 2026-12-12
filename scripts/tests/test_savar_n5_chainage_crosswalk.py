from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_savar_n5_chainage_crosswalk import audit_rows  # noqa: E402


def _crosswalk_row() -> dict[str, str]:
    return {
        "study_id": "savar",
        "event_id": "SAV-FLOOD-2023-001",
        "road_no": "N5",
        "event_location_role": "media-landmark proxy; not event GPS",
        "nearest_lrp_id": "LRP014e",
        "nearest_lrp_chainage_km": "14.195",
        "proxy_to_nearest_lrp_distance_m": "77.8",
        "proxy_to_osm_edge_distance_m": "57.2",
        "iri_section_overlap": "none",
        "chainage_assignment_status": "nearest_reference_only_not_assigned",
        "rhd_lrp_source_url": "https://rhd.gov.bd/lrp",
        "rhd_iri_source_url": "https://rhd.gov.bd/report.pdf",
        "limitations": "proxy only",
    }


def _iri_rows() -> list[dict[str, str]]:
    return [
        {
            "study_id": "savar",
            "road_no": "N5",
            "chainage_start_km": "0.00",
            "chainage_end_km": "10.00",
        },
        {
            "study_id": "savar",
            "road_no": "N5",
            "chainage_start_km": "17.00",
            "chainage_end_km": "22.34",
        },
    ]


def test_event_proxy_is_not_assigned_an_exact_chainage_and_iri_sections_do_not_cover_it():
    report = audit_rows([_crosswalk_row()], _iri_rows())
    assert report["status"] == "pass"
    assert report["nearest_lrp_chainage_context_km"] == 14.195
    assert report["iri_sections_covering_nearest_lrp_context"] == []


def test_a_new_iri_section_covering_the_event_context_requires_review():
    rows = _iri_rows() + [
        {
            "study_id": "savar",
            "road_no": "N5",
            "chainage_start_km": "14.0",
            "chainage_end_km": "15.0",
        }
    ]
    report = audit_rows([_crosswalk_row()], rows)
    assert report["status"] == "fail"
    assert any("overlaps" in error for error in report["errors"])


def test_event_location_cannot_be_promoted_from_landmark_proxy_to_event_gps():
    row = _crosswalk_row()
    row["event_location_role"] = "surveyed event GPS"
    report = audit_rows([row], _iri_rows())
    assert report["status"] == "fail"
