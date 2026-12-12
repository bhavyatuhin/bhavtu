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

As of 11 December 2026, the BBS official tables and Census India PCA workbook are identified, but neither the official local census extract nor a compatible administrative boundary layer has been archived and spatially matched in this repository. No new census population values or local population validation results are claimed by this protocol.


## Remote intake update — 12 December 2026

A partial Savar Census 2022 intake is now staged in `data/validation/savar_bbs_2022_union_census_u01_mirror.csv`. It contains 12 union-level U01 rows transcribed from the Wikimedia Commons structured mirror of the Dhaka Division table, with BBS geocodes, household totals, sex totals and age bands. These 12 rows sum to 1,914,920 people and 627,632 households. This is **not** the full Savar Upazila total: Savar Paurashava/ward records are not represented in the 12-row extract, and no administrative polygon crosswalk has been completed. The official BBS portal lists the Union Statistics and Urban Area Report publications, but the original BBS table file is not yet archived locally.

For Bhayli, the official ORGI catalog confirms Ward 26 and its exact code. A separate secondary transcription lead reports 8,750 residents and 1,929 households; it is isolated in `data/validation/bhayli_census_2011_ward_secondary_lead.csv` and is **not accepted** as the official PCA workbook extraction. The official crosswalk's population fields remain blank until the ORGI workbook is downloaded and reconciled.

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

The official BBS *Bangladesh Statistical Yearbook 2024*, Table 2.06, reports Savar Paurashava population **384,093** (male 198,719 + female 185,374) and **113,559 households**. The 12-person population difference from C01 is explained by C01's 12 Hijra residents. The 75-household difference (Yearbook above C01) is **unresolved** and is retained in `data/validation/savar_bbs_yearbook_2024_paurashava_crosscheck.csv`; it may reflect definition or revision differences, but no explanation is assumed.

Reproducible files:

- `data/validation/savar_bbs_2022_union_census_u01_mirror.csv`
- `data/validation/savar_bbs_2022_c01_household_population_mirror.csv`
- `data/validation/savar_bbs_yearbook_2024_paurashava_crosscheck.csv`
- `scripts/audit_savar_census_reconciliation.py`

C01/U01 are structured mirrors, not the original BBS files. The BBS Yearbook is an official publication. The population hierarchy reconciles, but this is **not yet a project-circle comparison**: the exact 2022 administrative polygons have not been acquired and spatially overlaid with the project-defined Savar circle.
