# R-ACCESS validation gate status

**Updated:** 12 December 2026  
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

**Next remote gate:** acquire current RSDMS/GIS geometry and dated condition fields for these four road IDs; reconcile full road lengths and tender chainages to OSM; preserve survey date and method. Keep procurement, inventory, pavement condition and passability as separate evidence types.


## 3. Healthcare-facility verification

**Status: incomplete — two pending Savar candidates and two pending Bhayli candidates, zero verified matches.**

- The current Ministry of Health and Family Welfare-hosted DGHS profile (facility record 79 / code 10000083; last updated 9 December 2026) identifies Savar Upazila Health Complex and provides a coordinate. It reports 50 latest beds and lists Emergency, OPD, IPD, pharmacy, pathology and ambulance services. These are registry-reported attributes, not independently observed current operations, staffing or capacity.
- The separate DGHS facility-head dashboard corroborates the institution name within the same health authority; it is not independent-agency or field-location confirmation. The OSM candidate remains 87.68 m from the registry coordinate, so the spatial match remains pending.
- The Savar Upazila Health Complex OSM node candidate is approximately 87.68 m from the DGHS coordinate. The match remains 'pending'.
- A second Savar candidate, CRP node `621454326`, is approximately 41.5 m from the map pin linked by CRP's official contact page. The WHO SEARO public-health-institution database independently lists CRP at the same Chapain, Savar address. It remains pending until a second-person review confirms the map pin and OSM geometry relationship; rehabilitation services are not treated as general emergency-hospital capability.
- The older Savar Upazila administration page reports 29 community clinics and 8 union health/family-planning centres. The DGHS aggregate reports 37 Community Clinics and 9 Union Health Centers. The historical page and DGHS categories may differ in date and definition; neither is silently treated as ground truth.
- The current DGHS Organization Summary reports Savar registry counts of 1 Upazila Health Complex, 2 Union Health Sub Centers, 37 Community Clinics, 84 Private Hospitals/Clinics, 16 NGO Hospitals/Clinics, 98 Consultancy & Diagnostic Centers, 1 Combined Military Hospital and 3 "Other" records. These are administrative category counts, not a spatial inventory; categories do not establish emergency capability, public access or live operations. The counts are archived in `data/validation/savar_dghs_registry_summary_2026.csv`.
- The two Union Health Sub Centers are Aminbazar (code 10000081) and Birulia (10000082), recorded as unlocated discovery leads in `data/validation/savar_dghs_facility_discovery.csv`.
- The full filtered DGHS Savar Organization List export is not archived.
- Gujarat's official Clinical Establishments approved-establishment search interface has been identified; the Vadodara-filtered result set/export has not yet been acquired.
- Sterling's current operator location page links a Google Maps pin at 22.285151, 73.129754, approximately 10.5 m from OSM node 7866013225; NABH independently corroborates the named Bhayli institution/address. The operator-linked pin is not a surveyed entrance or footprint, so second-person geometry review is still required and the match remains pending.
- A secondary transcription reports Bhayli PHC ABDM HFR ID IN2410002982 / NIN 4242877654 and address Opp. Juni Bavari. These identifiers are leads only until retrieved from the primary HFR registry; no coordinates are available.
- Remote Bhayli checks added a Sterling Cancer Hospital candidate (OSM node `7866013225`) supported by NABH accreditation and a government-hosted HWBF empanelment list. The operator-linked map pin is approximately 10.5 m from the OSM node; this strengthens the location comparison but is not an independent survey or facility-footprint confirmation.
- The NHM Gujarat 24x7 PHC directory lists Bhayali under Chhani (Vadodara); a generic OSM Primary Health Centre node (7866013236) is a candidate only because the directory supplies no facility ID, address or coordinates.
- Both Bhayli records remain pending; the facility audit still counts zero verified matches.
- Bhayli's official facility registry export and facility-level crosswalk remain unacquired; no facility-level match is claimed there.

**Gate to promote:** archive the complete official facility inventory and provenance; reconcile candidate names/types/administrative units and coordinates; resolve the 87.68 m offset against the actual entrance/location; obtain a distinct corroborating source or authorised field confirmation; have a second reviewer record the decision. Keep current operating status, public access, emergency capability and capacity as separate attributes with their own current evidence.

## 4. Population validation

**Status: Bhayli administrative 2011 Census row verified; project-circle boundary match pending. Savar population remains partial.**

- The official ORGI PCA TV workbook for Vadodara, Gujarat (catalog 6677/resource 9754) was acquired and its unique Bhayli (OG) Ward 0026 row extracted from sheet `EB-2419`, row 270, with the source header on row 1.
- The exact location code is `24 486 03898 802596 0026` (Rural MDDS 519925). The official row reports 1,929 households and 8,750 people (4,553 male; 4,197 female). The sex totals reconcile.
- Children aged 0–6: 869; literate: 6,969; illiterate: 1,781; workers: 3,682. The structured extract and workbook checksum/provenance are recorded in the population evidence branch and its GitHub Actions artifact.
- The Bhayli Ward 26 polygon has not been acquired or overlaid with the project-defined study circle. These 2011 ward values are an administrative benchmark only, not the study-circle population or a current estimate.
- Savar's 12 union-level 2022 records remain a partial intake transcribed from a structured mirror. They exclude Paurashava/ward units and are not a complete Savar Upazila total; no compatible 2022 boundary overlay has been completed.

**Gate to promote:** obtain the exact 2011 Bhayli Ward 26 boundary and compatible Savar 2022 administrative polygons, spatially intersect them with the project circles, quantify overlap/coverage and only then compare administrative counts with WorldPop model weights.

## 5. Promotion rules

- A passing software test means the code behaves as tested; it does not validate the underlying real-world data.
- pending, ambiguous, unmatched and synthetic records never count as verified facilities or successful hardware tests.
- A current open/closed state needs its own time-stamped evidence.
- A facility identity match does not establish emergency-service capability or capacity.
- No retrospective event, flood extent, road closure, sensor reading or field observation may be created from a model output.

## 6. Current machine-readable audits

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
