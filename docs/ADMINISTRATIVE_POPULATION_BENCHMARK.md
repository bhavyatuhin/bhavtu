# Administrative population benchmark protocol

## Purpose

Compare an official census total with a WorldPop raster sum over the **same administrative polygon**. This tests agreement at an aggregate geography; it does not establish that either source is correct at 100 m or household scale.

Do not allocate a whole union, ward or village total directly to the project-defined 14 km² circle. The two study circles are analytical extents, not administrative units.

## Official benchmark sources

### Savar, Bangladesh

- Bangladesh Bureau of Statistics (BBS), [Population and Housing Census 2022 reports](https://bbs.portal.gov.bd/pages/static-pages/6922e073933eb65569e27220): official page lists Union Statistics (uploaded 30 June 2025) and the Urban Area Report (uploaded 9 March 2025).
- BBS [Population and Housing Census 2022 portal](https://pcs.icms.gov.bd/): District Series and Community Series tables are published through the census portal.
- Acquire the relevant Savar Paurashava/ward geography as well as any intersecting union polygons. The project circle must be spatially overlaid against the actual 2022 administrative units before selecting a benchmark. Do not assume that a rural union total represents the circle or that union coverage includes municipal wards.

### Bhayli, Vadodara, India

- Office of the Registrar General & Census Commissioner, India, [PCA TV — Vadodara district, Gujarat, 2011](https://censusindia.gov.in/nada/index.php/catalog/6677), catalogue ID `PC11_PCA-TV-2419`.
- Official workbook: [DDW_PCA2419_2011_MDDS with UI.xlsx](https://censusindia.gov.in/nada/index.php/catalog/6677/download/9754/DDW_PCA2419_2011_MDDS%20with%20UI.xlsx).
- The catalogue identifies **Bhayli (OG) Ward No. 0026**, location code `24 486 03898 802596 0026` (rural MDDS code `519925`). The census workbook provides ward-level population and household fields.
- Use a compatible Bhayli OG Ward 26 polygon from the same census geography or an authoritative municipal boundary source. Do not substitute a Survey of India village polygon, TP-3/TP-4 planning boundary or the project circle without a documented geographic crosswalk.

## Reproducible comparison

The script `scripts/compare_admin_population_to_worldpop.py` reads an administrative polygon layer and a WorldPop population-count GeoTIFF. Required vector attributes default to:

- `admin_code`: official, stable administrative geocode (unique in the input).
- `admin_name`: source name.
- `census_population`: total population for that exact unit and reference year.
- `census_year`: census reference year.

Example after the official inputs have been acquired and inspected:

```bash
uv run --project backend python scripts/compare_admin_population_to_worldpop.py \
  --boundaries data/raw/boundaries/savar_bbs_2022_admin.geojson \
  --raster data/raw/population/worldpop/savar_2022_100m.tif \
  --study-id savar \
  --source-id bbs_population_housing_census_2022 \
  --raster-year 2022 \
  --output data/processed/savar/population_benchmark_v1
```

Use the corresponding Census India 2011 ward polygon and a temporally compatible WorldPop product for Bhayli. The existing 2025 WorldPop raster can be included as a separate temporal comparison, but the 14-year gap from the 2011 census must remain explicit and must not be interpreted as a direct accuracy test.

The script reports:

- Pixel-centre zonal sum as the primary raster extraction.
- All-touched zonal sum as a boundary-cell sensitivity check, not a second estimate.
- Census-to-raster reference-year gap, raster footprint coverage, ratio and percentage difference.
- SHA-256 hashes for both source files.

It does not produce a pass/fail judgement. A discrepancy can reflect census reference year, boundary vintage, raster modelling, raster-cell selection or source-unit mismatch. Investigate those before attributing error to either source.

## Intake and acceptance gates

Before running the comparison:

1. Archive the original official workbook/table and the matching official boundary geometry. Record the direct source URL, retrieval date, licence/terms, file size and SHA-256.
2. Preserve the exact census geocode and unit type. Confirm that the geometry and population row refer to the same administrative vintage.
3. Inspect CRS, geometry validity, duplicate geocodes, polygon coverage and boundary overlap. Repair only with a recorded, reproducible method; never silently dissolve unlike units.
4. Confirm that the WorldPop raster stores population counts per pixel, not density. Record product, year, resolution, constrained/unconstrained status and checksum.
5. Prefer matching reference years. If years differ, retain the difference and use the result as a temporal comparison only.
6. Keep Savar and Bhayli outputs separate.

## Current acquisition status

As of 13 December 2026, the official ORGI Bhayli (OG) Ward 26 PCA workbook has been acquired and extracted (1,929 households; 8,750 people), and the official BBS Statistical Yearbook 2024 table has been cross-checked for Savar Paurashava (384,093 people; 113,559 households). Savar C01/U01 detail remains a Wikimedia Commons structured mirror, not an archived original BBS file. The corresponding administrative polygons for either study circle have not been acquired and spatially matched. These administrative totals therefore do not validate population inside either project circle.


## Remote intake update — 12 December 2026

A partial Savar Census 2022 intake is now staged in `data/validation/savar_bbs_2022_union_census_u01_mirror.csv`. It contains 12 union-level U01 rows transcribed from the Wikimedia Commons structured mirror of the Dhaka Division table, with BBS geocodes, household totals, sex totals and age bands. These 12 rows sum to 1,914,920 people and 627,632 households. This is **not** the full Savar Upazila total: Savar Paurashava/ward records are not represented in the 12-row extract, and no administrative polygon crosswalk has been completed. The official BBS portal lists the Union Statistics and Urban Area Report publications, but the original BBS table file is not yet archived locally.

For Bhayli, the official ORGI PCA TV workbook is now acquired and extracted. The unique Ward 26 row is retained in data/validation/bhayli_census_2011_ward26_verified_extract.csv, with workbook checksum and acquisition provenance in data/validation/bhayli_census_2011_ward26_provenance.json. The separate secondary lead remains non-authoritative and is superseded by the official extraction.

The new `scripts/audit_census_intake.py` checks the Savar mirror arithmetic/provenance, prevents duplicate geocodes, keeps the Bhayli secondary lead separate, and rejects numeric values in the primary Bhayli crosswalk while its official workbook is unacquired. It does not spatially match the project circles or generate a census-to-WorldPop comparison.

See `docs/REMOTE_VALIDATION_DATA_INTEGRATION_20261212.md` for the complete remote acquisition status and road/hazard/facility validation registers.


### Savar C01/U01/Yearbook reconciliation — 12 December 2026

The U01 age/sex-band intake contains 12 Savar union records totalling 1,914,920 persons. A separate C01 structured mirror contains the same 12 unions at 1,915,092 persons, plus 172 Hijra residents. The **172-person difference is fully explained** by the C01 Hijra category; the U01 age/sex-band values equal the C01 male + female sums.

The C01 hierarchy also closes arithmetically:

- Savar Upazila: **2,311,796**.
- 12 unions: **1,915,092**.
- Savar Paurashava: **384,105**.
- Savar Cantonment: **12,599**.
- 12 unions + Paurashava + Cantonment = **2,311,796**.
- The nine C01 Paurashava ward records sum to **384,105 people** and **113,484 households**, matching the Paurashava C01 row.

The official BBS *Bangladesh Statistical Yearbook 2024*, Table 2.06, reports Savar Paurashava population **384,093** (male 198,719 + female 185,374) and **113,559 households**. The C01 mirror Paurashava row is **384,105**, including **12 Hijra**; the 12-person difference exactly matches that category count, consistent with the Yearbook male-plus-female total. The 75-household difference (Yearbook above C01) remains **unresolved** and is retained in data/validation/savar_bbs_yearbook_2024_paurashava_crosscheck.csv.

Reproducible files:

- `data/validation/savar_bbs_2022_union_census_u01_mirror.csv`
- `data/validation/savar_bbs_2022_c01_household_population_mirror.csv`
- `data/validation/savar_bbs_yearbook_2024_paurashava_crosscheck.csv`
- `scripts/audit_savar_census_reconciliation.py`

C01/U01 are structured mirrors, not the original BBS files. The BBS Yearbook is an official publication. The population hierarchy reconciles, but this is **not yet a project-circle comparison**: the exact 2022 administrative polygons have not been acquired and spatially overlaid with the project-defined Savar circle.


## Population validation status — 13 December 2026

**Administrative source arithmetic: passed with source provenance caveats. Project-circle crosswalk: still pending for both areas.**

### Savar

- Official BBS Bangladesh Statistical Yearbook 2024, Table 2.06, gives 2022 Savar Paurashava population **384,093** (male 198,719; female 185,374) and **113,559 households**.
- The C01 and U01 files in this repository are Wikimedia Commons structured mirrors, not archived original BBS downloads. Their arithmetic is internally consistent: 12 unions sum to **1,915,092** in C01 including 172 Hijra residents; U01 age/sex-band totals sum to **1,914,920**, excluding that category in this extract. Nine Paurashava ward rows sum to **384,105** people and **113,484** households, matching the C01 Paurashava row. Twelve unions + Paurashava + cantonment sum to the C01 Upazila total of **2,311,796**.
- The Yearbook male-plus-female total is 12 below the C01 Paurashava count, matching the C01 Paurashava's 12 Hijra residents. The separate **75-household** discrepancy remains unresolved.
- BBS's official census page lists the 2022 Union Statistics and Urban Area Report publications; however, original local C01/U01 table files and compatible official 2022 Savar municipal ward boundaries are not archived here. The RHD Union/Ward Boundary ArcGIS service was inspected at metadata level only; no feature geometry or exact source vintage was acquired. A third-party ArcGIS layer labelled BBS 2022 is union-level, not a verified Paurashava ward layer.

### Bhayli

- The official ORGI PCA TV workbook extraction confirms **Bhayli (OG) Ward 26**, census location code 24 486 03898 802596 0026: **1,929 households; 8,750 people** (4,553 male; 4,197 female). It also reports 869 children aged 0–6, 6,969 literate people, 1,781 illiterate people and 3,682 workers.
- ORGI's Vadodara District Census Handbook Part XII-A (catalog 398, 2015) and Map Division are authoritative map-resource leads. The catalogue lists the official volume, but its PDF download endpoint was not retrievable in this remote session. No Ward 26 polygon has been extracted or georeferenced. The third-party 12-feature Vadodara municipal ward dataset remains rejected because it lacks the ORGI Ward 0026 geocode and a documented 2011 boundary vintage.

### Why the gate is not fully closed

Both project circles are custom 14 km² projected circles, not census administrative units. Savar's circle is centered at 90.25718 E, 23.84713 N; Bhayli's at 73.12697 E, 22.29052 N. Their current geometry metadata is explicitly candidate_pending_validation_and_visual_review. No official 2022 Savar municipal ward or 2011 Bhayli Ward 26 geometry has been matched to these circles. The corresponding WorldPop 2025 100 m raster sums (Savar **362,679.87**; Bhayli **73,123.52**) remain modelled estimates over the project circles, not official census counts. They are not treated as a census-to-WorldPop validation because source years and administrative geographies do not match.

The complete machine-readable result is data/validation/population_remote_validation_2026-12-13.json. It records the administrative arithmetic, source-status separation, WorldPop model totals and unresolved spatial gates.
