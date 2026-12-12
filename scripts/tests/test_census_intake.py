from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_census_intake import audit_census_intake  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def _rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _inputs():
    return (
        _rows(ROOT / "data/validation/savar_bbs_2022_union_census_u01_mirror.csv"),
        _rows(ROOT / "data/validation/bhayli_census_2011_ward_secondary_lead.csv"),
        _rows(ROOT / "data/validation/bhayli_census_2011_ward_crosswalk.csv"),
    )


def test_committed_census_intake_passes_arithmetic_and_provenance():
    result = audit_census_intake(*_inputs())
    assert result["status"] == "pass"
    assert result["savar_union_record_count"] == 12
    assert result["savar_partial_union_population_sum"] == 1_914_920
    assert result["savar_partial_union_households_sum"] == 627_632
    assert result["bhayli_primary_official_population_accepted"] is True
    assert result["bhayli_official_population_total"] == 8_750
    assert result["bhayli_official_households"] == 1_929
    assert result["project_circle_spatial_crosswalk_complete"] is False


def test_census_intake_rejects_duplicate_savar_geocode():
    savar, bhayli, official = _inputs()
    savar[1]["bbs_geocode"] = savar[0]["bbs_geocode"]
    result = audit_census_intake(savar, bhayli, official)
    assert result["status"] == "fail"
    assert any("non-empty and unique" in error for error in result["errors"])


def test_census_intake_rejects_inconsistent_population_age_or_sex_totals():
    savar, bhayli, official = _inputs()
    savar[0]["population_female"] = "1"
    result = audit_census_intake(savar, bhayli, official)
    assert result["status"] == "fail"
    assert any("male + female" in error for error in result["errors"])


def test_census_intake_does_not_promote_secondary_bhayli_value():
    savar, bhayli, official = _inputs()
    bhayli[0]["acceptance_status"] = "verified_official_workbook_extraction"
    result = audit_census_intake(savar, bhayli, official)
    assert result["status"] == "fail"
    assert any("must remain labelled as secondary" in error for error in result["errors"])


def test_census_intake_rejects_inconsistent_official_bhayli_sex_totals():
    savar, bhayli, official = _inputs()
    official[0]["population_female"] = "4196"
    result = audit_census_intake(savar, bhayli, official)
    assert result["status"] == "fail"
    assert any("male + female" in error for error in result["errors"])
