# Remote healthcare-facility verification protocol

**Scope:** remote verification of the four healthcare features already used by the Savar and Bhayli project scenarios. This protocol does not claim to be a complete census of every facility in either study circle.

## Remote verification standard

A candidate may be counted as a **remote identity/location match** when all of the following are recorded:

1. A facility-specific official registry or operator record identifies the institution and facility type.
2. A second source from a different issuing authority independently corroborates the institution, locality, address or service category.
3. An available registry coordinate or independently published map point is compared with the OSM feature using a reproducible WGS84 distance calculation.
4. Source dates, identifiers, authority names, coordinate provenance, matching method and limitations are recorded in `data/validation/healthcare_facility_verification.csv`.
5. Current operating status and public access remain `unknown` unless an authoritative timestamped source directly establishes them. Do not infer either from a directory listing, accreditation, phone hours or an OSM tag.
6. Capacity is recorded only when a source explicitly states a value and unit; distinguish reported capacity from observed usable capacity.

Remote evidence can support a name/type/location match. It cannot establish a surveyed entrance, site footprint, current staffing, live service availability, emergency response performance or current usable bed capacity.

## Current four-record cross-check

| Record | Primary identity source | Independent corroboration | Location comparison | Decision |
|---|---|---|---:|---|
| SAV-DGHS-0001 | DGHS facility profile, code 10000083 | Google Maps place listing, same named complex on Savar Thana Road | DGHS coordinate to OSM: 87.68 m | Remote match |
| SAV-CRP-0001 | CRP official Savar centre page and linked map pin | WHO SEARO Public Health Institution record 30 | Operator map pin to OSM: 41.5 m | Remote match |
| BHY-NHM-0001 | NHM Gujarat 24x7 PHC directory | Vadodara Municipal Corporation Heat Wave Action Plan 2024, printed page 29 | Public Plus Code 74JH+Q9V recovered to a point 5.04 m from OSM | Remote match |
| BHY-NABH-0001 | Sterling Hospitals Bhayli location page | NABH certificate H-2020-0740; government HWBF empanelment provides additional support | Operator-linked map pin to OSM: 10.5 m | Remote match |

The Bhayli PHC coordinate is derived from a publicly listed short Plus Code using the Bhayli locality reference; it is not a coordinate supplied by the NHM or VMC records. The Savar Upazila Health Complex coordinate is 87.68 m from its OSM point, so the decision is at site-area level rather than an entrance/footprint match.

## Audit interpretation

`scripts/audit_facility_verification.py` enforces record completeness, recognised source types, distinct issuing authorities, timestamps for any claimed open/closed observation, coordinate-pair consistency, coordinate-derived distance, and duplicate-match rejection. The audit verifies the structure of the evidence record; it does not automatically establish that an external link is genuine or that the facility is currently operating.

For the remote-only review, the reviewer field explicitly records an AI-assisted cross-source evidence review. It does not represent a second human reviewer or a field visit. A future authority-supervised pilot should independently recheck the four links and site entrances before the network is used for operational decisions.

## Promotion and limitations

- `confirmed_match` means remote identity and point/location evidence is corroborated by distinct sources. It does not mean field-verified.
- `observed_operating_status=unknown` and `public_access_status=unknown` are intentional for all four records.
- Savar's 50 beds are retained only as a DGHS registry-reported value, not a current observed capacity.
- CRP is a specialist rehabilitation institution; do not treat it as a general emergency hospital.
- Sterling's emergency/clinical service scope is accreditation/operator-reported, not directly observed.
- The four selected scenario features have been adjudicated. This does not prove completeness of all healthcare facilities in Savar or Bhayli; complete study-area coverage would require full official facility inventories and boundary-compatible spatial reconciliation.
