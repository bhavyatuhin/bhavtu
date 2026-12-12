# DGHS-to-OSM facility reconciliation workflow

## Purpose

The DGHS Savar organization-summary report provides upazila-wide type counts but no individual coordinates or IDs. One coordinate-bearing DGHS profile is archived for Savar Upazila Health Complex (facility code 10000083), alongside a separate DGHS facility-head dashboard entry. These corroborate the named institution within the same health authority; they do not independently confirm the OSM point. A historical Savar Upazila administration page reports different aggregate counts (29 community clinics and 8 union health/family-planning centres) from the DGHS aggregate (37 and 9 respectively). The older page is context only, not a current inventory. This workflow remains designed for the complete filtered DGHS Organization List export and conservative candidate generation against OSM.

It does **not** automatically accept matches.

## Required DGHS export fields

The default CSV schema is:

- `facility_id`: stable DGHS registry identifier.
- `facility_name`, `facility_name_en`, `facility_name_bn`: official name variants where available.
- `facility_type`: DGHS facility type.
- `district`, `upazila`: administrative filters.
- `active_status`: registry status field, preserved but not treated as proof of current operation.

The detailed export may use different headers. The CLI supports field-name overrides. Keep the original downloaded workbook unchanged and record its source URL, filters, retrieval date, file size and SHA-256 before converting a working copy to CSV.

A blank intake header is provided at `data/templates/dghs_facility_export_template.csv`.

## Candidate generation

`scripts/reconcile_dghs_osm_facilities.py`:

1. Filters the DGHS CSV to the exact requested district and upazila.
2. Classifies OSM features using the shared `facility_taxonomy.py` taxonomy.
3. Uses exact registry-code tags first where available.
4. Otherwise considers exact or high-similarity names only when DGHS and OSM service types are compatible.
5. Excludes generic name-only matches such as a bare “Community Clinic”.
6. Retains exact-code conflicts with service type or administrative tags for manual review.
7. Flags multiple candidates and OSM features reused by multiple DGHS records.
8. Writes a CSV candidate table and JSON audit with SHA-256 hashes of both inputs.

Example after the Savar-filtered DGHS export has been archived:

```bash
uv run --project backend python scripts/reconcile_dghs_osm_facilities.py \
  --dghs-csv data/raw/dghs/savar_organization_list.csv \
  --osm-geojson data/processed/savar/essential_facilities/savar_healthcare_facilities_buffer_2km.geojson \
  --district-value Dhaka \
  --upazila-value Savar \
  --output data/processed/savar/healthcare/dghs_osm_reconciliation_v1
```

For non-default CSV headers, pass `--id-field`, `--name-field`, `--name-en-field`, `--name-bn-field`, `--type-field`, `--district-field`, `--upazila-field` and `--active-field` with the exact export column names.

## Review statuses

- `manual_review_required`: name/type candidate; not verified.
- `ambiguous_multiple_candidates`: more than one OSM candidate for a DGHS record.
- `shared_osm_candidate_multiple_registry_records`: an OSM feature is suggested for more than one DGHS record.
- `manual_type_review_required`: exact registry code exists but the service type is incompatible or unclassified.
- `exact_code_admin_mismatch_review_required`: exact code candidate conflicts with explicit OSM administrative tags.
- `unmatched_registry_record`: no candidate in the study-area OSM extract.
- `excluded_non_care_or_unclassified_type`: no compatible care-service class; review the DGHS type before including it in an accessibility graph.

No status means “verified”. A person must inspect the original DGHS record, OSM tags, locality/address, geometry and service role before promoting a candidate to a reviewed match.

## Important scope limits

- The OSM input is the committed 2 km study-area buffer extract, not a complete Savar Upazila inventory. An unmatched DGHS record may simply lie outside that buffer.
- OSM administrative tags may be absent. Missing tags are recorded as `not_tagged`, not treated as proof of an administrative match.
- The tool does not geocode DGHS addresses, verify facility entrances, check opening hours or capacity, or prove public eligibility.
- DGHS “active” status is not proof that a facility is currently open or capable of emergency care.
- Diagnostic centres, blood banks, training institutes and ambiguous “Other” records are not interchangeable with hospitals or primary-care facilities.

## Current acquisition status

As of 12 December 2026:
- The DGHS Savar aggregate summary is archived (259 records across 13 registry categories; categories include non-clinical and ancillary facilities).
- One coordinate-bearing official DGHS profile is archived for Savar Upazila Health Complex (facility code 10000083; profile last updated 9 December 2026).
- A separate DGHS facility-head dashboard lists the same named institution, but remains within the same health authority and does not verify the mapped entrance/location.
- The Savar Upazila administration's older static page reports 29 community clinics and 8 union health/family-planning centres, compared with DGHS aggregate counts of 37 Community Clinics and 9 Union Health Centers. The page is historical and category definitions may differ; no count is selected as ground truth.
- The one OSM candidate is 87.68 m from the DGHS profile coordinate and remains pending. No field location check or second independent agency source is archived.
- The detailed, complete Savar-filtered DGHS Organization List export is still not archived. The reconciliation tool has synthetic regression tests but has not been run against a complete real registry export.

No facility is promoted to a verified OSM match by these source checks.

## Remote Bhayli facility evidence update — 12 December 2026

Remote-only source review identified two additional facility candidates in the existing Bhayli 2 km healthcare extract:

1. **Sterling Cancer Hospital** — OSM node `7866013225` at 22.285062 N, 73.129788 E. The NABH accreditation document identifies Sterling Cancer Hospital at Plot 49, TP-3, Block 225, Bhayli, Vadodara, with certificate H-2020-0740 valid through 26 August 2027 and an accreditation scope that includes Emergency Medicine. A government-hosted HWBF Vadodara empanelment list independently repeats the facility name and Bhayli address, with stated validity through 13 October 2027. GAIL's public empanelled-provider directory also lists the same hospital in Village Bhayli. These sources materially strengthen the institution-identity candidate, but none supplies coordinates that establish the OSM point. The match remains **pending**. Accreditation/empanelment does not prove present opening, staffed emergency cover, 24/7 service, public eligibility or capacity.
2. **Bhayali Primary Health Centre** — the National Health Mission Gujarat 24x7 PHC directory lists “Bhayali” under Chhani (Vadodara), entry 156. The buffered OSM extract contains a generic “Primary Health Centre” node (`7866013236`, 22.282026 N, 73.128396 E). The directory has no stable facility ID, address or coordinates; the spelling/admin-area association is not sufficient to prove that the generic OSM point is this PHC. Match remains **pending**. The directory's 24x7 designation is not a live operating-status observation.

Both candidates are recorded in `data/validation/healthcare_facility_verification.csv` and the independent-source register. The facility audit must continue to report zero verified matches until the exact point/identity relationship meets the evidence rules. This is remote documentary corroboration, not a field visit.

## Additional remote registry and operator cross-check — 12 December 2026

A second remote pass identified the official Gujarat Clinical Establishments approved-establishment search interface. It is operated by the Gujarat Health and Family Welfare Department and exposes district filtering plus columns for establishment name, address, GCERA registration number, type and registration validity. The indexed page returned an empty table before a district was selected; **no Vadodara-filtered export or establishment-level result was acquired**. The portal is now registered as a primary source to query, but its discovery is not counted as a facility match.

For **Sterling Cancer Hospital, Bhayli**, the operator's own Vadodara location/contact pages repeat the exact Plot 49, TP 3, Block 225, opposite Radheshyam Avenue, behind Waves Club, Bhayli address. This is useful first-party corroboration alongside NABH and HWBF, but it is not an independent regulator record and publishes no coordinates. The OSM point remains pending.

For **Bhayli Primary Health Centre**, a secondary aggregator transcribes an ABDM HFR facility ID `IN2410002982`, NIN `4242877654`, and address Opp. Juni Bavari, Vadodara 391410, citing an HFR retrieval in November 2026 and the 7 October 2016 MoHFW All India Health Centres Directory. This is a valuable retrieval lead, not a primary-source confirmation: the official HFR record has not yet been retrieved, the legacy directory may be stale, and neither inspected source provides coordinates. The generic OSM PHC point remains pending.

The facility register now preserves the secondary HFR identifier as explicitly unverified, the address lead, and the official Gujarat register search interface. No candidate is promoted to verified. No current opening, emergency response, staffing, public eligibility or capacity claim is made.


## Evidence-independence safeguard — 12 December 2026

The facility verification audit now records the issuing authority for each of the two corroborating sources. A proposed `confirmed_match` must cite two distinct issuing authorities; two separate pages or record types from one authority do not count as independent corroboration. This directly prevents the Savar DGHS profile and DGHS facility-head dashboard from being treated as two independent sources. Existing records have blank authority fields because they remain pending, and the current verified-match count remains zero.


## Additional Ministry of Health and Family Welfare cross-check — December 2026

The Ministry of Health and Family Welfare, Clinical Establishments Division (DGHS), publishes Gujarat clinical-establishment data in three PDF parts on its national data page ([national publication index](https://clinicalestablishments.mohfw.gov.in/en/node/1390)). The October 2026 dataset is labelled as registration details through 7 October 2026. Part 2 lists **Bhayli Urban Primary Health Centre**, near Bhayli D Mart, Bhayli, Vadodara 391410 (record 23392); record 23393 repeats the same facility and address. Part 3 lists **Sterling Hospitals Bhyali Vadodra**, opposite Radheshyam Avenue, behind Waves Club, Bhayli, Vadodara 391410 (record 45155); record 45156 repeats the same facility and address. These repeated rows are duplicates within one publication, not independent facilities or separate corroborating sources.

This is a material improvement over the earlier secondary-only Bhayli PHC lead and provides central-government publication evidence for the Sterling identity/address. It does **not** provide coordinates, entrance geometry or evidence that either OSM point is the correct physical facility. The national publication may reproduce state-submitted data, so it should not automatically be treated as independent of the Gujarat state register. For Bhayli PHC, NHM Gujarat's 24x7 PHC directory and the MoHFW publication are retained as separate issuing sources, but the match remains pending. For Sterling, NABH and HWBF remain distinct issuing authorities; the MoHFW listing is an additional cross-check, not a third independent facility observation.

All candidates remain pending until identity-to-geometry matching is supported by authoritative coordinates or equivalent precise location evidence. No live operating status, staffed emergency service, public eligibility, capacity or response-time claim is inferred from registry inclusion.


## Additional Savar rehabilitation-facility location candidate — 12 December 2026

The existing Savar healthcare extract contains OSM node `621454326`, named **C R P**, tagged `amenity=hospital`, at 23.8562496 N, 90.265914 E. CRP Bangladesh's official [contact page](https://www.crp-bangladesh.org/contact) identifies its head office at Chapain, Savar, Dhaka-1343 and links to a Google Maps place pin resolving to 23.8566069 N, 90.2657922 E. The OSM point is approximately **41.5 m** from that operator-linked map point. Separately, the WHO South-East Asia [Public Health Institutions database](https://apps.searo.who.int/PHI/Institute/Details/30) lists the Centre for the Rehabilitation of the Paralysed (CRP), Savar, at CRP-Chapain, Savar, Dhaka 1343 (Institute ID 30). These are distinct issuing authorities and materially strengthen the identity/address and approximate-location case.

The candidate is added as `SAV-CRP-0001` and remains **pending**. A second-person review is still needed to inspect the map pin against the OSM geometry and facility footprint. The CRP rehabilitation role must not be conflated with general emergency-hospital capability. No current staffing, emergency availability, public eligibility or capacity is inferred. The new sources are registered separately in `data/validation/independent_validation_sources.json`.


## Sterling Bhayli operator-linked map-pin comparison — 12 December 2026

The current Sterling Hospitals Vadodara location page identifies the Bhayli site and links a Google Maps pin resolving to **22.285151 N, 73.129754 E**. The OSM candidate node `7866013225` is at **22.285062 N, 73.129788 E**, an approximate straight-line offset of **10.5 m**. NABH independently identifies Sterling Cancer Hospital at the Bhayli address; HWBF and the Ministry's October 2026 Gujarat publication also repeat the Bhayli address. This materially strengthens the remote candidate, but the map pin is operator-linked rather than an independent survey, and proximity does not establish the OSM feature footprint or entrance. The record therefore remains **pending** until a second reviewer inspects the map pin against the OSM geometry. No site-specific live emergency availability, staffing, public eligibility or capacity is inferred from the operator's general Vadodara service descriptions.


## Savar N5 road-chainage cross-check — 12 December 2026

A separate road-reference check found that the 6 October 2023 media-landmark-derived N5 road proxy is approximately 53.43 m from RHD LRP 014e at chainage 14.195 km. The RHD 2025-26 IRI maintenance row currently in the project is chainage 17.00–22.34 km, so it does not cover the event proxy's nearest LRP. This prevents the annual IRI value from being presented as a condition observation for the reported waterlogging location. See `data/validation/savar_n5_lrp_event_crosswalk.csv` and `scripts/audit_savar_n5_chainage_crosswalk.py`. This is a remote spatial-reference check only; it does not establish event GPS, flood depth, passability or a carriageway-level match.
