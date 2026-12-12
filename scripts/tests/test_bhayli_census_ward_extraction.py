from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "extract_bhayli_census_ward_row.py"
SPEC = importlib.util.spec_from_file_location("bhayli_census_extractor", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
EXTRACTOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EXTRACTOR)
find_bhayli_ward_rows = EXTRACTOR.find_bhayli_ward_rows


class FakeSheet:
    title = "PCA"

    def __init__(self, rows):
        self.rows = rows

    def iter_rows(self, values_only=False):
        assert values_only
        return iter(self.rows)


class FakeWorkbook:
    def __init__(self, rows):
        self.worksheets = [FakeSheet(rows)]


def test_matches_only_exact_bhayli_ward_and_town_code():
    workbook = FakeWorkbook(
        [
            ("Gujarat", "Vadodara", "Bhayli (OG)", "802596", 26),
            ("Gujarat", "Vadodara", "Bhayli (OG)", "802596", "0025"),
            ("Gujarat", "Vadodara", "Other village", "802596", "0026"),
        ]
    )
    matches = find_bhayli_ward_rows(workbook)
    assert len(matches) == 1
    assert matches[0]["sheet"] == "PCA"
    assert matches[0]["row_number"] == 1


def test_does_not_match_when_town_code_is_missing():
    workbook = FakeWorkbook([("Bhayli (OG)", "WARD NO.-0026")])
    assert find_bhayli_ward_rows(workbook) == []


def test_preserves_multiple_matches_for_fail_closed_caller():
    workbook = FakeWorkbook(
        [
            ("Bhayli (OG)", "802596", "0026"),
            ("Bhayli (OG)", "802596", "0026"),
        ]
    )
    assert len(find_bhayli_ward_rows(workbook)) == 2
