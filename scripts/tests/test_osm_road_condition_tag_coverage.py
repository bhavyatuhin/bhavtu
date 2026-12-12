from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_osm_road_condition_tag_coverage import audit_features  # noqa: E402


def test_surface_coverage_counts_unknown_separately_from_known_values():
    features = [
        {"properties": {"surface": "asphalt", "maxspeed": "30"}},
        {"properties": {"surface": None, "maxspeed": None}},
        {"properties": {"surface": "unpaved", "condition": None}},
    ]
    result = audit_features("test", features)
    assert result["road_segment_count"] == 3
    assert result["fields"]["surface"]["tagged_count"] == 2
    assert result["fields"]["surface"]["missing_count"] == 1
    assert result["fields"]["surface"]["coverage_percent"] == 66.667
    assert result["fields"]["condition"]["tagged_count"] == 0
    assert "not measure pavement condition" in result["interpretation"]


def test_missing_surface_is_not_classified_as_bad_condition():
    features = [{"properties": {"surface": None}}]
    result = audit_features("test", features)
    assert result["fields"]["surface"]["coverage_percent"] == 0
    assert result["fields"]["surface"]["value_counts"] == {}
    assert result["fields"]["condition"]["missing_count"] == 1
