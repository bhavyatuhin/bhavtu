# Savar LGED road-condition extract request and acceptance checklist

**Scope:** remote acquisition of current, dated section-level road inventory and condition evidence for the four Savar LGED roads already identified in the official 2017 inventory and 2026–27 procurement notices.

## Exact road-code query set

| LGED road code | Official inventory name | 2017 inventory length | 2026–27 notice / chainage |
|---|---|---:|---|
| 326723014 | Fulbaria Bus Stand Bazar–Bongaon UP via Balighata Road | 5.45 km | RD-02; 1.150–2.100 km |
| 326725016 | Panpara–Fulbaria Bus Stand Road | 1.00 km | RD-03; 0.000–0.600 km |
| 326725077 | Varari–Towel Factory Road | 1.20 km | RD-04; 0.000–0.566 km |
| 326724352 | Nischintapur School–Buripara Mia Market–Gumail Road | 1.10 km | RD-07; 0.120–0.580 km |

The 2017 lengths are historical inventory attributes. Tender chainages describe procurement scope, not verified construction completion or present pavement condition.

## Official acquisition interfaces

1. **LGED Road and Structure Database Management System (RSDMS):** https://rsdms.lged.gov.bd/home/landingpage  
   The public interface documents Division, District, Upazila, Road Type and Road Code filters, with Search, Print and Export controls. The RSDMS description identifies road location, condition, CVD, IRI, AADT, construction history and maintenance history as managed attributes.
2. **LGED public GIS map:** https://gis.lged.gov.bd/Map/Public/published-map  
   The public map documents Road ID/Name, AADT, IRI, CVD, construction-year and last-maintenance-year filters, plus road inventory report export.
3. **Official LGED GIS user guide:** https://gis.lged.gov.bd/Content/UserGuide.pdf  
   Pages 39 and 65 describe road search filters and single-road inventory report export to Excel.

The pages were verified as official source interfaces, but no query result or current Savar section-level extract was returned by static remote retrieval. Do not report an empty search as proof that a road is absent. This document is a precise acquisition specification, not a claim that the data has been retrieved.

## Required export package

For each road code, preserve the unmodified source export and capture:

- query timestamp, selected Division/District/Upazila/Road Type filters, exact Road Code entered, and whether the result was one exact match or multiple candidates;
- road code, official road name, road type/classification, total length, surface-type breakdown and inventory revision/date;
- geometry in its native CRS, segment/section identifiers, start/end chainage, carriageway/direction where relevant;
- IRI and CVD values with survey date, survey method, units, section length and direction;
- AADT with count date, method and vehicle-class coverage;
- construction and maintenance dates, work type, chainage limits, package/contract identifiers, and completion/as-built status if held;
- bridge/culvert inventory and any recorded condition fields, with structure IDs and chainage/location;
- source filename, download URL, byte size, SHA-256 and any export warnings or missing fields.

If the public interface cannot export geometry or dated condition fields, record the exact unavailable field and request the section-level GIS/road-inventory extract from the responsible LGED office. Do not substitute an undated map screenshot for the underlying data.

## Spatial crosswalk acceptance

1. Validate the four exported road codes against the official 2017 names and lengths; investigate any renamed, split, merged or duplicate code.
2. Keep each LGED route/section geometry in its original CRS and record any transformation used.
3. Match geometry to OSM by spatial overlap and topology, not name alone. Preserve one-to-many and many-to-one matches, unmatched sections, overlap length, and distance/geometry residuals.
4. Reconcile the 2026 tender chainages and the two 2022 scheme-history chainages against the exported LGED linear reference. Do not assume chainage origin or carriageway without metadata.
5. Keep current pavement-condition survey, construction history, and event-time passability as three separate evidence types.
6. A current IRI/CVD/AADT record is not a flood-time passability observation. Tender or scheme records are not as-built certificates unless the signed completion record is present.

## Current gate

**Open — no dated Savar section-level RSDMS/GIS export or matched LGED geometry has been acquired in this remote session.** The four road identities and historical inventory lengths are corroborated; present condition and flood-time passability remain unverified. The interface exposes the necessary query/export workflow, but the static remote tools available here cannot submit its interactive form or download the resulting export. No road is marked absent, good, bad, passable or impassable on the basis of missing records.
