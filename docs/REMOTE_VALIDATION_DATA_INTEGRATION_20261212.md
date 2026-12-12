# Remote validation data integration — 12 December 2026

## What was added in this pass

This is an evidence-intake improvement, not a claim that field observations or official exports have been acquired.

### Population and census

- Added `data/validation/savar_bbs_2022_union_census_u01_mirror.csv`: 12 Savar union rows from the structured Wikimedia Commons U01 Dhaka Division table, preserving BBS geocodes, household totals and age bands. The U01 age/sex total is **1,914,920** across the 12 unions.
- Added `data/validation/savar_bbs_2022_c01_household_population_mirror.csv`: C01 rows for the 12 unions, nine Savar Paurashava wards, Paurashava, Savar Cantonment and the Upazila aggregate. The 12 union C01 population is **1,915,092**, exactly **172 higher** than U01; the C01 union rows report **172 Hijra residents**, so the apparent population variation is explained by U01's male/female age-band total excluding that category.
- C01's full Savar Upazila total is **2,311,796**. The sum of the 12 unions (**1,915,092**), Savar Paurashava (**384,105**) and Savar Cantonment (**12,599**) equals that Upazila total exactly. The nine ward rows also sum exactly to the C01 Paurashava population (**384,105**) and households (**113,484**).
- Added the official BBS *Bangladesh Statistical Yearbook 2024*, Table 2.06, Paurashava cross-check: it reports **384,093** population (male + female), 12 below C01's 384,105; this difference is again the 12 Hijra residents. It reports **113,559** households, 75 above C01's 113,484; that household discrepancy remains unresolved and is retained rather than silently harmonised.
- C01 and U01 are structured Wikimedia Commons mirrors, not the original BBS table files. The Yearbook is an official BBS publication. These administrative totals do not represent the project circle.
- Added `data/validation/bhayli_census_2011_ward_secondary_lead.csv` with a secondary transcription for the exact ORGI Bhayli (OG) Ward 26 code: 8,750 population, 4,553 male, 4,197 female and 1,929 households. These values remain **lead-only** until reconciled against the official PCA workbook.
- The official ORGI catalogue confirms the 2011 Vadodara PCA TV dataset, ward-level geographic granularity, and Bhayli (OG) Ward 26 code `24 486 03898 802596 0026`. The official XLSX download could not be retrieved in this remote pass; the existing primary crosswalk therefore keeps all numeric fields blank.
- No census-to-WorldPop comparison has been run: compatible 2022 Savar and 2011 Bhayli administrative polygons are not yet archived and spatially matched to the project circles.

### Reproducibility

- Added `scripts/audit_census_intake.py` and `scripts/audit_savar_census_reconciliation.py` with tests. The audits check unique BBS geocodes, non-negative values, male/female and age-band arithmetic, C01/U01/Hijra reconciliation, the Upazila component sum, the nine-ward/Paurashava sum, the official Yearbook cross-check, provenance and the rule that secondary Bhayli values cannot be promoted into the official crosswalk.
- The audit keeps the project-circle crosswalk unassigned and the Bhayli secondary values separate from the official ORGI workbook crosswalk.

Run locally:

```bash
python scripts/audit_census_intake.py \
  --savar-csv data/validation/savar_bbs_2022_union_census_u01_mirror.csv \
  --bhayli-secondary-csv data/validation/bhayli_census_2011_ward_secondary_lead.csv \
  --bhayli-official-crosswalk-csv data/validation/bhayli_census_2011_ward_crosswalk.csv \
  --output reports/census_intake_audit.json
```

### Road-condition evidence

Added `data/validation/road_condition_source_register.csv` and source-registry records for:

- **Savar LGED roads:** LGED RSDMS describes road condition, CVD, IRI, AADT, construction/maintenance history, bridges and culverts. No filtered Savar export has been acquired.
- **Savar N5:** RHD's official digital mapping describes national/regional/zilla roads and condition/maintenance information. No dated Savar N5 section-level extract has been acquired. RHD legacy RMMS explicitly warns that its information is under review.
- **Bhayli:** Gujarat R&B's GujRAMS is an official road/bridge asset-management lead. VMC's GIS infrastructure platform is documented as integrating roads and stormwater assets. Neither has yielded a public Bhayli feature-level extract in this pass.
- The next data operation is not another OSM analysis: establish the managing authority for each candidate link, then obtain dated road-section geometry/chainage, pavement condition, IRI where available, maintenance history and structure records. Compare agency links to OSM only after geometry/chainage matching.

No road-condition measurement has been fabricated. OSM road class/surface tags and media reports are not measured pavement condition or flood-time passability.

A stronger first-party road-condition source was acquired for the Savar N5 corridor. The RHD **Annual Maintenance and Rehabilitation Needs Report 2026-27** states that 21,130.30 km of paved highways were surveyed in FY 2025-26 using Roughometer-IV. Its maintenance-needs appendix lists two Dhaka-division N5 left-carriageway sections: chainage 0.00–10.00 km (10.00 km) and 17.00–22.34 km (5.34 km), both with average IRI **3.89** and a recommended **50 mm overlay**. The 17.00–22.34 km section is a candidate for the Savar N5 event corridor, but chainage origin and carriageway have not yet been matched to the event landmark/OSM segment. These are dated pavement-roughness records, not flood-time passability observations; an overlay recommendation does not prove the work was completed. Exact rows are stored in `data/validation/savar_rhd_n5_2025_26_iri_candidate_sections.csv`.

For Bhayli, a 4 August 2024 report attributes to VMC 165 metric tonnes of hot-mix use and about 1,400 pothole repairs citywide. It does not identify Bhayli roads, so it is recorded only as citywide context. The local VMC/Gu jRAMS feature-level extract remains unacquired.

A reproducible OSM attribute-coverage audit was added. In the current 2 km road buffers, Savar has 13,993 road segments with 1,064 surface tags (**7.60%**); Bhayli has 23,302 segments with 224 surface tags (**0.96%**). Neither area has any OSM `condition`, `smoothness`, `tracktype` or `width` tags in these extracts. Maximum-speed tags are present on 718 Savar segments (5.13%) and 218 Bhayli segments (0.94%). These are completeness statistics for OSM metadata, not measured road quality; an untagged surface is unknown, not assumed poor. The baseline is recorded in `data/validation/osm_road_condition_tag_coverage.csv` and checked by `scripts/audit_osm_road_condition_tag_coverage.py`.

### Hazard validation

Added `data/validation/hazard_event_validation_register.csv` to keep the four current event contexts distinct:

- Savar N5, 6 October 2023: reported disruption near a named landmark; 11 ASF catalogue scenes intersect the proxy, none acquired on the reported date, and no imagery has been classified.
- Bhayli TP-3/TP-4 2019 report: publication date is not a precise event date; the 31 July regional rainfall context has no same-day scene in the existing five-scene catalogue, and the first later scene is 31 days afterward.
- Bhayli evacuation: the 25 July 2026 article says VMC evacuated 24 people from waterlogged Bhayli areas on Friday 24 July. This is area-level evidence without street coordinates or measured depths.
- Bhayli pump deployment: the 1 August 2026 article says VMC deployed pumps in Bhayli and Bil on Friday 31 July where stormwater drainage was incomplete. This is response context, not a mapped flood polygon or road-condition observation.
- Added `scripts/query_bhayli_sentinel1_catalog_2026.py` and `.github/workflows/bhayli-sentinel1-2026-catalog.yml` to search ASF Sentinel-1 IW GRD metadata for the Bhayli boundary from 17 July through 8 August 2026, and count acquisitions on 24 and 31 July (India local dates). The workflow output is `data/raw/bhayli/sentinel1_catalog_2026_july_context.json`; the first automated query completed successfully and its metadata is committed on `main`.

The ASF search found 4 scenes in the 17 July–8 August window, none on the reported action dates 24 July or 31 July (India local dates). Two frames (515 and 520) are present on both 20 July and 1 August from Sentinel-1D, descending path 34, IW GRD-HD, VV+VH. These create candidate 12-day pre/post pairs: 20 July is four days before the 24 July evacuation report and 12 days before the 1 August scene; for the 31 July pump report, 20 July is eleven days before and 1 August is one day after. The products are about 1.02–1.06 GB each. They have not been downloaded or classified; the pairs are catalogue candidates, not flood evidence.

The next remote hazard gate is to assess whether the two frame-matched pre/post pairs are suitable for download and classification, preserve acquisition time/orbit/polarisation and quality masks, and compare detections with independent event evidence. A non-detection must not be described as proof of dry roads. No event-scale classified flood extent is claimed by this update.

### Facility validation

The facility evidence register remains conservative:

- Four candidate records are pending and zero are confirmed.
- Sterling Bhayli now has an operator-linked map pin about 10.5 m from its OSM node, alongside independent NABH/HWBF institution/address evidence. The operator pin is not a surveyed footprint; the candidate remains pending.
- CRP Savar has an operator-linked map point about 41.5 m from its OSM node and a separate WHO SEARO institutional record. It remains pending second-person geometry review.
- Bhayli PHC has NHM and MoHFW publication identity/address evidence but no authoritative coordinates for the OSM point.
- Savar Upazila Health Complex still has an 87.68 m DGHS-to-OSM offset and same-authority corroboration only.
- No current staffing, live opening, emergency availability, public eligibility or facility capacity is inferred from directory/accreditation records.

The next remote-only facility gate is to retrieve primary HFR / DGHS / Gujarat clinical-establishment records where possible, then independently review authoritative pins against OSM feature geometry and preserve unresolved cases as pending. Registry inclusion is not operational verification.

## Acceptance status

| Workstream | Current result | Still blocking a defensible full validation |
|---|---|---|
| Savar census | 12 union rows transcribed and arithmetic-audited as a structured mirror | Original BBS files, Paurashava/ward rows, compatible official polygons, project-circle crosswalk |
| Bhayli census | Exact official ward identity; secondary numeric lead recorded separately | Official PCA XLSX and ward polygon; reconcile secondary values; temporal comparison to 2025 WorldPop |
| Savar road condition | Official LGED/RHD source pathways documented | Dated local section-level exports and geometry/chainage crosswalk |
| Bhayli road condition | Official Gujarat R&B/VMC source pathways documented | Establish road jurisdiction and obtain dated local road/asset extracts |
| Hazard | Event chronology and available SAR windows explicitly registered | Event-matched imagery classification, independent flood extent/depth/passability observations |
| Facilities | Remote identity/address/location evidence improved | Four candidate-to-OSM geometry reviews; primary registry retrieval; live operational status/capacity remain unverified |

**Do not replace these gaps with inferred values.** The project circles are analytical extents, not administrative units. Census totals are only comparable to WorldPop after the same administrative polygon is used. Road-condition inventory is not flood-time passability. Satellite water detection is not a road-depth measurement.
