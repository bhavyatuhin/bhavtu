# Population validation status

**Updated:** 13 December 2026  
**Scope:** Savar, Bangladesh and Bhayli, Vadodara, India.  
**Current status:** Administrative population checks are materially advanced, but spatial boundary matching to the two custom project circles remains pending.

## Savar — 2022 census references

The official Bangladesh Bureau of Statistics Bangladesh Statistical Yearbook 2024, Table 2.06, records Savar Paurashava at **384,093 residents** (198,719 male and 185,374 female) and **113,559 households** for census reference year 2022. Source row: data/validation/savar_bbs_yearbook_2024_paurashava_crosscheck.csv.

The C01 and U01 files in this repository are structured mirrors of BBS tables, not archived original BBS downloads. Their arithmetic is internally consistent:

| Check | Value | Result |
|---|---:|---|
| C01 12-union population | 1,915,092 | Includes 172 Hijra |
| U01 12-union age/sex total | 1,914,920 | Excludes Hijra in this extract |
| Nine Paurashava ward population sum | 384,105 | Matches C01 Paurashava |
| Nine Paurashava ward household sum | 113,484 | Matches C01 Paurashava |
| 12 unions + Paurashava + cantonment | 2,311,796 | Matches C01 Upazila |
| C01 Paurashava less BBS Yearbook population | 12 | Matches C01 Paurashava Hijra count |
| Yearbook households less C01 households | 75 | Unresolved |

The 12-person population difference is consistent with the Yearbook's published male-plus-female sum and C01's separately counted Hijra residents. The 75-household discrepancy remains unresolved; do not silently harmonise the records.

The BBS portal lists the 2022 Union Statistics and Urban Area Report. The project files still do not archive the original BBS C01/U01 source files or a compatible official 2022 Savar Paurashava ward boundary layer. A public RHD Union/Ward Boundary ArcGIS service was inspected only at metadata level; no feature geometry or exact source vintage was acquired. A third-party ArcGIS layer labelled BBS 2022 is union-level, not a verified Paurashava ward layer.

## Bhayli — official Census 2011 Ward 26 row

The ORGI official PCA TV workbook extraction confirms **Bhayli (OG) Ward 26**, census location code 24 486 03898 802596 0026:

| Indicator | Census 2011 |
|---|---:|
| Households | 1,929 |
| Population | 8,750 |
| Male | 4,553 |
| Female | 4,197 |
| Children aged 0–6 | 869 |
| Literate | 6,969 |
| Illiterate | 1,781 |
| Workers | 3,682 |

The extracted row is in data/validation/bhayli_census_2011_ward26_verified_extract.csv; workbook checksum and acquisition provenance are recorded alongside it. The source is ORGI PCA TV Vadodara catalog 6677.

ORGI's Vadodara District Census Handbook Part XII-A (catalog 398, 2015) and Map Division are now recorded as authoritative map leads. The catalogue lists the official volume, but its PDF download endpoint was not retrievable in this remote session. No Ward 26 polygon has been extracted or georeferenced. The third-party 12-feature Vadodara municipal ward dataset remains rejected because it lacks the ORGI Ward 0026 geocode and a documented 2011 boundary vintage.

## Project-circle WorldPop values — not census totals

The existing WorldPop Global2 R2025A constrained 100 m model gives raster-fraction sums of **362,679.87** for Savar and **73,123.52** for Bhayli over the project-defined circles. These are modelled grid-cell weights, not observed people, household counts or administrative census values. They are not a valid census-to-raster comparison against the whole Savar Paurashava or Bhayli Ward 26.

Both project boundaries are project-created 14 km² circles with status candidate_pending_validation_and_visual_review. No population total from an administrative unit has been allocated to these circles.

## Acceptance gate

- [x] Bhayli Ward 26 official PCA workbook row acquired, extracted and checksum recorded.
- [x] Savar BBS Yearbook municipal benchmark recorded and cross-checked against C01/U01 mirror arithmetic.
- [x] Savar hierarchy and ward sums close arithmetically within the retained C01 mirror.
- [x] Source discrepancies and non-official mirror provenance preserved.
- [ ] Official Bhayli Census Ward 26 polygon obtained and georeferenced.
- [ ] Official Savar 2022 Paurashava ward polygons obtained and matched by geocode.
- [ ] Both administrative geometries overlaid with the project circles with coverage and uncertainty reported.
- [ ] Census-to-WorldPop comparisons run only after exact geography and year compatibility are documented.

Machine-readable detail: data/validation/population_remote_validation_2026-12-13.json. See also docs/ADMINISTRATIVE_POPULATION_BENCHMARK.md and docs/BHAYLI_CENSUS_WORKBOOK_ACQUISITION.md.

## Additional official BBS 2022 source route — 13 December 2026

The Bangladesh Bureau of Statistics' official Population & Housing Census 2022 portal lists both **Population and Housing Census 2022: Union Statistics** (uploaded 30 June 2025) and **Population and Housing Census 2022: Urban Area Report** (uploaded 9 March 2025). The BBS portal therefore provides a more direct next source route than relying only on the 2024 Statistical Yearbook benchmark.

- Official BBS census portal: https://bbs.portal.gov.bd/site/page/b432a7e5-8b4d-4dac-a76c-a9be4e85828c
- Official BBS census landing page: https://bbs.gov.bd/pages/static-pages/6922e073933eb65569e27220
- National Library ISBN catalogue identifies the 2025 *Population and Housing Census 2022, Urban Area Report* as a BBS publication: https://isbn.nanl.gov.bd/book/9789844752955
- Official BBS e-service catalogue lists the census indicator family “Area, Households, Population, Density by Residence and Community”: https://eservicetraining.bbs.gov.bd/service/1

The portal confirms that the detailed publications exist, but the static page retrieval in this remote session did not expose the individual file URLs or the Savar Paurashava table rows. No new population value or ward geometry is inferred from the catalogue. The unresolved 75-household difference between the Yearbook (113,559) and the C01 mirror (113,484) remains open. Next acquisition is the Savar Paurashava entry and its ward/mahalla tables from the BBS Urban Area Report, plus the official 2022 Paurashava ward boundary dataset keyed to BBS administrative codes.

The 2022 census methodology notes that urban areas include City Corporations, Cantonments, Paurashavas, Growth Centres and Upazila Headquarters not declared as Paurashavas; do not assume the study circle is coextensive with any of these units.
