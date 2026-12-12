# R-ACCESS validation gate status

**Updated:** 13 December 2026  
**Purpose:** Separate completed software checks from independent real-world evidence.

## 1. Independent model and event validation

**Status: computational checks implemented; event-scale external validation remains limited.**

- The comparable road-topology audit checks Savar and Bhayli graph construction, directionality, access restrictions, facility snapping and unconnected endpoint handling.
- A separate shortest-path/reference implementation cross-check is maintained in the network validation tests.
- Savar's 6 October 2023 N5 waterlogging event is media-reported. Its mapped point is a landmark proxy. The Sentinel-1 catalogue has no acquisition on the reported date; no local imagery has been classified.
- Bhayli's TP-3/TP-4 waterlogging evidence is recurring area-level reporting, not a discrete event GPS record. No event-scale local flood classification or surveyed road passability is available.
- Official source discovery has identified candidate independent population, road, facility and boundary sources, but no compatible independent geometry set has yet been fully acquired and spatially reconciled to both project circles.

**Gate to promote:** acquire a date- and geography-compatible independent dataset; preserve source files and provenance; spatially match it with an explicit CRS and uncertainty; compare model outputs without tuning against the same validation sample; publish discrepancies and limitations.

## 2. Road asset and condition validation

**Status: official asset identity and historical inventory lengths corroborated; current pavement condition and flood-time passability remain unverified.**

- Four LGED e-GP SAIRCIP notices identify Road IDs `326723014`, `326725016`, `326725077` and `326724352` and specify RCC improvement/drainage works and chainages. The notices are procurement records, not completed-work evidence.
- A separate 2017 LGED road-inventory publication independently lists the same four road codes and names, with inventory lengths of 5.45 km, 1.00 km, 1.20 km and 1.10 km respectively. The road-ID/name crosswalk to the tender notices is now archived in `data/validation/road_condition_source_register.csv`.
- The inventory publication is historical and does not provide current pavement condition or georeferenced geometry. Tender chainages are not yet matched to OSM segments.
- LGED's official 2022 project-scheme register also records earlier improvement packages on two of these same road IDs. For Road 326723014, GDP-3/D-69 lists RCC work at chainage 1.480-2.230 km; this overlaps the 2026 RD-02 tender's 1.150-2.100 km interval by 0.620 km. For Road 326725077, GDP-3/D-106 lists a separate 0.800-1.200 km segment, outside the 2026 RD-04 tender's 0.000-0.566 km interval. The register's final numeric field is retained without interpretation because its column heading could not be independently recovered. These are historical project records, not signed as-built certificates or current condition surveys.
- LGED RSDMS and GIS expose IRI, CVD, AADT, construction/maintenance history and road inventory reporting, but a dated Savar section-level condition export has not yet been acquired. No flood-time passability observations exist.



- A dated OSM road-tag coverage audit quantifies the mapping gap: Savar has 13,993 buffered segments, with surface tags on 1,064 (7.60%); Bhayli has 23,302 segments, with surface tags on 224 (0.96%). Neither extract contains any smoothness, tracktype, width or condition tags. This is a reproducible completeness measure, not a pavement survey: surface material cannot be interpreted as condition, and missing tags are unknown rather than poor roads. The source rows are recorded in `data/validation/road_condition_source_register.csv`.

**Next remote gate:** acquire current RSDMS/GIS geometry and dated condition fields for these four road IDs; reconcile full road lengths and tender chainages to OSM; preserve survey date and method. The exact query/export fields, four road codes, spatial crosswalk checks and fail-closed acceptance rules are now specified in `docs/SAVAR_LGED_ROAD_CONDITION_EXTRACT_REQUEST.md`. This request specification does not mean the interactive export has been retrieved. Keep procurement, inventory, pavement condition and passability as separate evidence types.


## 3. Healthcare-facility verification

**Status: remote identity/location reconciliation complete for the four healthcare features used by the current Savar and Bhayli scenarios (4/4 confirmed by distinct sources). Field operation, public access and facility entrances are not verified.**

- **Savar Upazila Health Complex — SAV-DGHS-0001:** DGHS profile 10000083 identifies the government Upazila Health Complex, gives coordinate 23.839453015171, 90.247844476711 and reports 50 beds plus Emergency/OPD/IPD/pharmacy/pathology/ambulance services. A separate Google Maps place listing identifies the same named complex on Savar Thana Road. The DGHS coordinate is 87.68 m from the OSM candidate; record this as a site-area identity match, not an entrance/footprint match. The 50-bed value is registry-reported only.
- **CRP Savar — SAV-CRP-0001:** CRP's official centre page provides the Savar head-office address and a map pin; WHO SEARO PHI record 30 independently identifies CRP-Chapain, Savar. The operator pin is 41.5 m from the OSM point. CRP is a rehabilitation institution; do not classify it as a general emergency hospital.
- **Bhayli UPHC — BHY-NHM-0001:** the NHM Gujarat directory lists Bhayali under Chhani/Vadodara. Vadodara Municipal Corporation's 2024 Heat Wave Action Plan (printed page 29) independently lists UPHC Bhayli near Bhayli D-Mart, with a medical officer, VMC email and contact. A public short Plus Code 74JH+Q9V resolves to a point 5.04 m from the OSM candidate; that point comes from a public listing, not the NHM/VMC registry itself.
- **Sterling Cancer Hospital, Bhayli — BHY-NABH-0001:** the operator's Bhayli location page identifies Plot 49, TP 3, Block 225, behind Waves Club; NABH certificate H-2020-0740 independently corroborates the named hospital and address and lists clinical services including Emergency Medicine. The operator-linked map point is 10.5 m from the OSM point. Government HWBF empanelment is an additional source. Accreditation and listing do not prove live staffing or current service availability.
- The machine-readable audit now requires distinct issuing authorities and records all four selected scenario features as remote cross-source matches. The reviewer field states AI-assisted remote evidence review; it does not invent a human second reviewer or field visit.
- For all four records, current operating status and public-access status remain `unknown`. The matches establish remote identity/type/location corroboration only; no entrance survey, live operational check or capacity check is claimed (apart from the explicitly registry-reported 50-bed Savar value).
- This is verification of the four project-selected features, not a complete health-facility census of either study circle. Full-area completeness still requires full official inventories and spatial coverage reconciliation.

## 4. Population validation

**Status: Bhayli administrative 2011 Census row verified; project-circle boundary match pending. Savar population remains partial.**

- The official ORGI PCA TV workbook for Vadodara, Gujarat (catalog 6677/resource 9754) was acquired and its unique Bhayli (OG) Ward 0026 row extracted from sheet `EB-2419`, row 270, with the source header on row 1.
- The exact location code is `24 486 03898 802596 0026` (Rural MDDS 519925). The official row reports 1,929 households and 8,750 people (4,553 male; 4,197 female). The sex totals reconcile.
- Children aged 0–6: 869; literate: 6,969; illiterate: 1,781; workers: 3,682. The structured extract and workbook checksum/provenance are recorded in the population evidence branch and its GitHub Actions artifact.
- The Bhayli Ward 26 polygon has not been acquired or overlaid with the project-defined study circle. These 2011 ward values are an administrative benchmark only, not the study-circle population or a current estimate.
- Savar's 12 union-level 2022 records remain a partial intake transcribed from a structured mirror. They exclude Paurashava/ward units and are not a complete Savar Upazila total; no compatible 2022 boundary overlay has been completed. The official BBS portal now confirms the 2022 Union Statistics and Urban Area Report publications; the exact Savar Paurashava table and ward geometry have not yet been acquired. The 75-household discrepancy between the Yearbook and C01 mirror remains unresolved.

**Gate to promote:** obtain the exact 2011 Bhayli Ward 26 boundary and compatible Savar 2022 administrative polygons, spatially intersect them with the project circles, quantify overlap/coverage and only then compare administrative counts with WorldPop model weights.

## 5. Hardware validation — remote-only scope

**Status: remote software behaviour documented; physical hardware testing is out of scope and not claimed.**

- Frontend tests exercise synthetic stale input, corrupt payload and unavailable-feed cases. Each must force `UNKNOWN`, clear the prior scenario result and require a fresh synthetic sample before classification resumes.
- The incident decision record preserves `input_quality_state` so that no-sample, fresh, stale, corrupt, unavailable-feed and invalid-threshold states remain auditable.
- There are zero physical hardware observations. Sensor calibration, complete-node power draw, radio performance, enclosure/environmental performance and field commissioning are not tested. The strict bench audit remains pending and must not be filled with synthetic measurements.
- The remote-only scope decision is recorded in `data/validation/remote_hardware_validation_scope_2026-12-13.json`. This closes the work that can be demonstrated in software without implying hardware certification.

## 6. Promotion rules

- A passing software test means the code behaves as tested; it does not validate the underlying real-world data.
- pending, ambiguous, unmatched and synthetic records never count as verified facilities or successful hardware tests.
- A current open/closed state needs its own time-stamped evidence.
- A facility identity match does not establish emergency-service capability or capacity.
- No retrospective event, flood extent, road closure, sensor reading or field observation may be created from a model output.

## 7. Current machine-readable audits

- Facility evidence: 'data/validation/healthcare_facility_verification.csv'
- Hardware evidence template: 'data/templates/hardware_validation_observations_template.csv'
- Independent source register: 'data/validation/independent_validation_sources.json'
- Independent event audit: 'scripts/audit_independent_validation_evidence.py'
- Facility audit: 'scripts/audit_facility_verification.py'
- Hardware audit: 'scripts/audit_hardware_validation.py'

The repository can enforce evidence quality and calculate metrics, but it cannot perform a physical field visit, independently observe a facility, or bench-test hardware remotely.


### Evidence independence rule — 12 December 2026

A confirmed facility-to-OSM match must cite two evidence sources issued by **different authorities**, not merely two pages, dashboards or record types from the same organisation. The facility evidence CSV therefore records the issuing authority for each source separately. The audit fails a proposed confirmation when either authority is missing or both authority names are identical (case-insensitive). This prevents, for example, a DGHS profile and a second DGHS dashboard entry from being counted as independent corroboration. Existing candidates remain pending; this change does not promote any facility.


### New remote source acquisition (12 December 2026)

- The Ministry of Health and Family Welfare / Clinical Establishments Division (DGHS) national data index now provides three Gujarat PDF parts. The October 2026 dataset is labelled through 7 October 2026.
- Part 2 lists Bhayli Urban Primary Health Centre, near Bhayli D Mart, Vadodara 391410 (record 23392; 23393 is a duplicate row).
- Part 3 lists Sterling Hospitals Bhyali Vadodra, behind Waves Club, Bhayli, Vadodara 391410 (record 45155; 45156 is a duplicate row).
- These records materially strengthen facility identity/address evidence. The national publication may reproduce state-submitted records; duplicate rows are not independent corroboration. Neither record includes coordinates, so both OSM point matches remain pending.
- The secondary ABDM HFR ID/NIN lead for Bhayli PHC remains unverified against the primary HFR portal. No current operating status, staffing, emergency availability, public access or capacity is inferred.


### Savar N5 chainage cross-check — 12 December 2026

The official RHD N5 linear-reference-point page lists LRP 014e (foot over bridge) at chainage 14.195 km and coordinates 23.8499441 N, 90.2582222 E. This is approximately 53.43 m from the project's nearest mapped N5 road reference for the 6 October 2023 media-reported waterlogging landmark. The cited RHD 2025-26 IRI maintenance row covers chainage 17.00–22.34 km, which begins 2.805 km after that nearest LRP. Therefore the IRI 3.89 value is **not spatially matched to the reported event road proxy** and must not be attributed to it. The new reproducible audit preserves this mismatch and its uncertainty in `data/processed/savar_n5_chainage_crosswalk/`. The event coordinate remains a landmark-derived proxy, not event GPS; LRP 014e is a reference marker, not a surveyed event location. A carriageway- and survey-aligned road-section geometry is still required before any IRI attribution.


### LGED public GIS/RSDMS interface re-check — 13 December 2026

The official LGED public GIS map was re-opened remotely. Its published-map interface exposes filters for Road ID, Road Name, AADT, IRI, CVD, construction year and last-maintenance year, plus an “Export Road Inventory Report” function. LGED's RSDMS landing page describes its managed attributes as road location, condition, CVD, IRI, AADT, construction history and maintenance history. This is a concrete remote acquisition route for the four known Savar LGED road IDs; however, no filtered local road records or downloadable geometry were retrieved during this check. The map's initial empty state (“No road found”) appears before a road query and is not evidence that the four roads are absent. The source register now records the interface, fields, date and exact retrieval gap. Next step is a four-ID/upazila query and preservation of the resulting report with its query date and field metadata. Until those rows are captured, current condition remains unverified.

### DGHS facility registry recency re-check — 13 December 2026

The official Ministry of Health and Family Welfare/DGHS detailed profile for Savar Upazila Health Complex (facility ID 79; code 10000083) reports its profile last updated 9 December 2026, establishment year 1982, coordinate 23.839453015171 N, 90.247844476711 E, government ownership, secondary/upazila facility level, and 50 registry-reported beds (21 male, 29 female; 0 paid and 50 free). The profile also lists contact details and services. This refreshes the source-recency check for SAV-DGHS-0001 but does not change its remote site-area match: the DGHS coordinate remains 87.68 m from the OSM point. The registry does not establish current staffing, current bed availability, public access or live emergency readiness; all remain unknown. No extra facility was added to routing based solely on an administrative listing.


### LGED RSDMS road-code export path re-check — 13 December 2026

The live official RSDMS landing page confirms a specific road-list acquisition path: it exposes District, Upazila and Road Type filters, a **Road Code** input, and **Search / Print / Export / Clear** controls. Its system description states that the database maintains georeferenced road location, condition, CVD, IRI, AADT, construction history and maintenance history. This is more actionable than a generic portal reference: the next query should use the four tender-crosswalk IDs already in the source register, then preserve the returned road-code rows and exported records with their retrieval date and metadata.

The static remote page fetch did not execute the portal's interactive search, so it returned no section-level records. No IRI, condition value, geometry or chainage has been acquired from this check. The road-condition gate remains open; no absence-of-record or condition inference is made from the unqueried page. Source: https://rsdms.lged.gov.bd/home/landingpage


### BBS 2022 population-source retrieval route — 13 December 2026

The official Bangladesh Bureau of Statistics census portal lists the Population and Housing Census 2022 publications, including the Urban Area Report and Union Statistics. The BBS e-service catalogue describes an area/household/population/density-by-residence-and-community service. The static portal retrieval did not expose the underlying Savar Paurashava/ward tables or compatible ward polygons, so no missing counts have been inferred and the 75-household discrepancy between the Yearbook and C01 mirror remains unresolved. Source routes: https://bbs.portal.gov.bd/site/page/b432a7e5-8b4d-4dac-a76c-a9be4e85828c ; https://bbs.gov.bd/pages/static-pages/6922e073933eb65569e27220 ; https://eservicetraining.bbs.gov.bd/service/1 .
