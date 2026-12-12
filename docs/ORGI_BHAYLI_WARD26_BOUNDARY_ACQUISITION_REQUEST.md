# Official 2011 Bhayli Ward 26 boundary acquisition request

**Purpose:** complete the spatial crosswalk for the already verified 2011 Census of India population row. This request is for source geometry only; it does not assume the ward polygon is available for public download.

## Exact geographic key

Request the Census 2011 town ward-boundary GIS record for:

- State: Gujarat (24)
- District: Vadodara (486)
- Sub-district: 03898
- Town: Bhayli (OG), town code **802596**
- Census ward: **0026**
- Rural MDDS code: **519925**
- Census reference: ORGI PCA TV, catalog 6677; worksheet `EB-2419`, row 270.

## Requested source artifact

Ask the Office of the Registrar General & Census Commissioner / Directorate of Census Operations, Gujarat, for the authoritative 2011 town ward-boundary record matching the key above. Prefer the original GIS vector (shapefile, GeoPackage, or equivalent). If no vector can be supplied, request the official map sheet or handbook plate at the best available resolution, with its map scale, projection/coordinate reference system, and enough marginal information to identify the town and ward.

Request the following metadata with the artifact:

1. Census town code and ward code carried by the feature or map.
2. Boundary reference date/vintage and responsible mapping authority.
3. Coordinate reference system / datum and units, if vector data.
4. Source map scale, sheet/page identifier, and any stated positional accuracy, if raster/map.
5. Whether the polygon represents Bhayli (OG) Ward 0026 as enumerated in Census 2011, including any subsequent boundary edits.
6. Any use, attribution, or redistribution conditions.

## Why this exact source is requested

ORGI's Census 2011 / RGI-NSDI presentation (Digital Library catalog 42614, PDF resource 46282) lists **“Town Showing ward boundary”** among available GIS database levels. ORGI's Digital Library also catalogs *Preparation of Ward Maps in Digital Format* (catalog 42621). These establish the programme-level source route, but neither record supplies the Bhayli Ward 0026 geometry itself.

The official PCA TV workbook independently identifies Bhayli (OG) Ward 0026 and its census codes. The population extract is therefore accepted at the administrative-row level, while the geometry remains a separate open gate.

## Acceptance checks when a source artifact is received

Do not accept a generic Vadodara municipal ward layer or a current ward map as a 2011 Census polygon without explicit lineage and code reconciliation.

- Preserve the received file unchanged and record retrieval date, source URL or correspondence reference, byte size, and SHA-256.
- Confirm that the artifact explicitly identifies town code 802596 and ward 0026, or document a defensible map-plate identification chain.
- Validate vector geometry, feature count, coordinate reference system, and topology; preserve the original geometry.
- For a scanned map, record georeferencing control-point coordinates and source, transformation method, and residual error. Digitise the ward outline separately and retain the control-point file.
- Compare the resulting ward polygon with the project's 14 km² study circle. Report ward area, circle area, intersection area, circle coverage by ward, ward coverage by circle, and geometry uncertainty.
- Do not allocate the full 8,750 ward residents to the project circle. Any areal interpolation must be a separately described model with explicit assumptions and uncertainty.
- Only after the geometry and boundary vintage pass review may the 2011 administrative total be used in a spatial comparison with the project's WorldPop raster estimate. Retain the 14-year temporal mismatch explicitly.

## Current state

**Not acquired.** No Bhayli Ward 0026 vector or map plate has been downloaded, georeferenced, digitised, or overlaid. The official 2011 Census population value remains valid for Ward 0026 as an administrative unit, but is not yet a valid population total for the project circle.
