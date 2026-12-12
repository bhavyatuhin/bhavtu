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

**Status: partial official asset/maintenance evidence; measured local condition and flood-time passability remain unverified.**

- Four LGED e-GP notices identify SAIRCIP Savar road packages RD-02, RD-03, RD-04 and RD-07, covering Road IDs `326723014`, `326725016`, `326725077` and `326724352`. The notices describe RCC improvements and associated drainage works, with tentative start/completion dates in 2027–2028. All four records are archived in `data/validation/road_condition_source_register.csv`.
- These are procurement-scope records, not condition surveys, as-built certificates, completion confirmations or observations of passability. Their road IDs and chainages have not yet been crosswalked to the OSM graph.
- RSDMS and the LGED GIS portal expose road inventory/condition attributes including IRI and maintenance history, but a dated Savar road-section extract is still not archived. No flood-time passability observations exist.

**Next remote gate:** obtain the tender schedule and as-built/completion record, match Road ID 326725016 to the project road geometry, and acquire dated RSDMS condition fields with their survey dates and methods. Keep procurement, condition and passability as separate evidence types.

## 2. Hardware validation

**Status: pending — zero measured observations.**

The hardware audit currently reports:
- observation_count = 0
- status = pending
- no measured sensor calibration, complete-node power, radio-link or fail-safe observations.

The CI-generated hardware report is a readiness audit, not a hardware test. Synthetic fixtures validate metric calculations only and are never device evidence.

**Gate to promote:** an appropriately qualified adult/technician must carry out the bench work on the exact documented hardware revisions. Preserve raw instrument evidence, calibration references, configuration, firmware revision, timestamps and predeclared acceptance limits. Enter only actual observations in 'data/validation/hardware_validation_observations.csv'; run 'scripts/audit_hardware_validation.py'. Do not infer field reliability, outdoor protection or radio coverage from bench results.

## 3. Healthcare-facility verification

**Status: incomplete — two pending Savar candidates and two pending Bhayli candidates, zero verified matches.**

- The current Ministry of Health and Family Welfare-hosted DGHS profile (facility record 79 / code 10000083; last updated 9 December 2026) identifies Savar Upazila Health Complex and provides a coordinate. It reports 50 latest beds and lists Emergency, OPD, IPD, pharmacy, pathology and ambulance services. These are registry-reported attributes, not independently observed current operations, staffing or capacity.
- The separate DGHS facility-head dashboard corroborates the institution name within the same health authority; it is not independent-agency or field-location confirmation. The OSM candidate remains 87.68 m from the registry coordinate, so the spatial match remains pending.
- The Savar Upazila Health Complex OSM node candidate is approximately 87.68 m from the DGHS coordinate. The match remains 'pending'.
- A second Savar candidate, CRP node `621454326`, is approximately 41.5 m from the map pin linked by CRP's official contact page. The WHO SEARO public-health-institution database independently lists CRP at the same Chapain, Savar address. It remains pending until a second-person review confirms the map pin and OSM geometry relationship; rehabilitation services are not treated as general emergency-hospital capability.
- The older Savar Upazila administration page reports 29 community clinics and 8 union health/family-planning centres. The DGHS aggregate reports 37 Community Clinics and 9 Union Health Centers. The historical page and DGHS categories may differ in date and definition; neither is silently treated as ground truth.
- The full filtered DGHS Savar Organization List export is not archived.
- Gujarat's official Clinical Establishments approved-establishment search interface has been identified; the Vadodara-filtered result set/export has not yet been acquired.
- Sterling's current operator location page links a Google Maps pin at 22.285151, 73.129754, approximately 10.5 m from OSM node 7866013225; NABH independently corroborates the named Bhayli institution/address. The operator-linked pin is not a surveyed entrance or footprint, so second-person geometry review is still required and the match remains pending.
- A secondary transcription reports Bhayli PHC ABDM HFR ID IN2410002982 / NIN 4242877654 and address Opp. Juni Bavari. These identifiers are leads only until retrieved from the primary HFR registry; no coordinates are available.
- Remote Bhayli checks added a Sterling Cancer Hospital candidate (OSM node `7866013225`) supported by NABH accreditation and a government-hosted HWBF empanelment list. The operator-linked map pin is approximately 10.5 m from the OSM node; this strengthens the location comparison but is not an independent survey or facility-footprint confirmation.
- The NHM Gujarat 24x7 PHC directory lists Bhayali under Chhani (Vadodara); a generic OSM Primary Health Centre node (7866013236) is a candidate only because the directory supplies no facility ID, address or coordinates.
- Both Bhayli records remain pending; the facility audit still counts zero verified matches.
- Bhayli's official facility registry export and facility-level crosswalk remain unacquired; no facility-level match is claimed there.

**Gate to promote:** archive the complete official facility inventory and provenance; reconcile candidate names/types/administrative units and coordinates; resolve the 87.68 m offset against the actual entrance/location; obtain a distinct corroborating source or authorised field confirmation; have a second reviewer record the decision. Keep current operating status, public access, emergency capability and capacity as separate attributes with their own current evidence.

## 4. Promotion rules

- A passing software test means the code behaves as tested; it does not validate the underlying real-world data.
- pending, ambiguous, unmatched and synthetic records never count as verified facilities or successful hardware tests.
- A current open/closed state needs its own time-stamped evidence.
- A facility identity match does not establish emergency-service capability or capacity.
- No retrospective event, flood extent, road closure, sensor reading or field observation may be created from a model output.

## 5. Current machine-readable audits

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
