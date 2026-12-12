from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from audit_savar_n5_chainage_crosswalk import (  # noqa: E402
    audit_rows,
    run_audit,
)


def test_event_proxy_matches_nearby_rhd_lrp_but_not_cited_iri_section():
    result = run_audit()
    nearest = result["nearest_rhd_lrp"]
    assert nearest["lrp_id"] == "sav_n5_lrp_014e"
    assert nearest["chainage_km"] == pytest.approx(14.195)
    assert nearest["distance_to_event_proxy_m"] == pytest.approx(53.43, abs=0.1)
    assert result["rhd_iri_section"]["nearest_lrp_inside_section"] is False
    assert result["rhd_iri_section"]["chainage_gap_from_nearest_lrp_to_section_start_km"] == pytest.approx(2.805)
    assert result["rhd_iri_section"]["attribution_result"] == "NOT_SPATIALLY_MATCHED_TO_CITED_IRI_SECTION"


def test_crosswalk_rejects_mixed_event_proxy_coordinates():
    import csv
    from audit_savar_n5_chainage_crosswalk import INPUT

    with INPUT.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    rows[0]["event_reference_latitude"] = "23.0"
    with pytest.raises(ValueError, match="same event-road proxy"):
        audit_rows(rows)


def test_crosswalk_rejects_wrong_issuing_authority():
    import csv
    from audit_savar_n5_chainage_crosswalk import INPUT

    with INPUT.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    rows[0]["source_authority"] = "Unknown"
    with pytest.raises(ValueError, match="issuing authority"):
        audit_rows(rows)
