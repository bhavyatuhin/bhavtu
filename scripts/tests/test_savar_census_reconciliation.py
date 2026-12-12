from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_savar_census_reconciliation import reconcile  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def inputs():
    return (
        rows(ROOT / "data/validation/savar_bbs_2022_c01_household_population_mirror.csv"),
        rows(ROOT / "data/validation/savar_bbs_2022_union_census_u01_mirror.csv"),
        rows(ROOT / "data/validation/savar_bbs_yearbook_2024_paurashava_crosscheck.csv"),
    )


def test_c01_u01_and_yearbook_reconcile_with_explicit_boundaries():
    result = reconcile(*inputs())
    assert result["status"] == "pass"
    assert result["c01_union_population_including_hijra"] == 1_915_092
    assert result["u01_union_population_from_age_sex_bands"] == 1_914_920
    assert result["c01_union_hijra_total"] == 172
    assert result["c01_minus_u01_union_difference_explained_by_hijra"] is True
    assert result["c01_upazila_population"] == 2_311_796
    assert result["c01_components_population"] == 2_311_796
    assert result["c01_component_sum_matches_upazila"] is True
    assert result["c01_paurashava_population"] == 384_105
    assert result["bbs_yearbook_paurashava_population"] == 384_093
    assert result["paurashava_population_difference_explained_by_hijra"] is True
    assert result["paurashava_household_difference_yearbook_minus_c01"] == 75


def test_census_reconciliation_rejects_a_broken_ward_sum():
    c01, u01, yearbook = inputs()
    ward = next(row for row in c01 if row["level"] == "ward")
    ward["population_total_incl_floating"] = str(
        int(ward["population_total_incl_floating"]) + 1
    )
    result = reconcile(c01, u01, yearbook)
    assert result["status"] == "fail"
    assert any("ward population_total_incl_floating" in error for error in result["errors"])


def test_census_reconciliation_rejects_a_broken_upazila_component_sum():
    c01, u01, yearbook = inputs()
    upazila = next(row for row in c01 if row["level"] == "upazila")
    upazila["population_total_incl_floating"] = str(
        int(upazila["population_total_incl_floating"]) + 1
    )
    result = reconcile(c01, u01, yearbook)
    assert result["status"] == "fail"
    assert any("Upazila total" in error for error in result["errors"])
