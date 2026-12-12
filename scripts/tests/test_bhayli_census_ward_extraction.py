from __future__ import annotations

import importlib.util
from pathlib import Path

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

    def iter_rows(self, min_row=1, max_row=None, values_only=False):
        assert values_only
        end = max_row if max_row is not None else len(self.rows)
        return iter(self.rows[min_row - 1 : end])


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


def test_header_detection_uses_official_pca_field_names_not_nearest_data_row():
    header = (
        "State",
        "District",
        "Subdistt",
        "Town/Village",
        "Ward",
        "Level",
        "Name",
        "TRU",
        "No_HH",
        "TOT_P",
        "TOT_M",
        "TOT_F",
    )
    data = (
        "24",
        "486",
        "03898",
        "802596",
        "0026",
        "WARD",
        "Bhayli (OG)",
        "Urban",
        1929,
        8750,
        4553,
        4197,
    )
    sheet = FakeSheet([header, data, data])
    assert EXTRACTOR.find_header_row(sheet, 2) == 1


def test_header_detection_fails_closed_without_unique_pca_header():
    from extract_bhayli_census_ward_row import find_header_row

    sheet = FakeSheet([("Name", "Ward"), ("Bhayli (OG)", "0026")])
    try:
        find_header_row(sheet, 2)
    except ValueError as exc:
        assert "exactly one official PCA header row" in str(exc)
    else:
        raise AssertionError("missing PCA header must fail closed")


def test_population_extraction_uses_exact_official_headers_and_checks_sex_totals():
    headers = ["No_HH", "TOT_P", "TOT_M", "TOT_F"]
    row = [1929, 8750, 4553, 4197]
    assert EXTRACTOR.extract_population_values(headers, row) == {
        "households_total": 1929,
        "population_total": 8750,
        "population_male": 4553,
        "population_female": 4197,
    }


def test_population_extraction_rejects_inconsistent_sex_totals():
    from extract_bhayli_census_ward_row import extract_population_values

    try:
        EXTRACTOR.extract_population_values(
            ["No_HH", "TOT_P", "TOT_M", "TOT_F"],
            [1929, 8750, 4553, 4196],
        )
    except ValueError as exc:
        assert "do not sum" in str(exc)
    else:
        raise AssertionError("inconsistent Census totals must fail closed")
