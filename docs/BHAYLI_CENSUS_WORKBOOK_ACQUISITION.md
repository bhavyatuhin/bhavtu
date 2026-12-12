# Bhayli Census 2011 workbook acquisition

The catalog identifies the original ORGI resource as catalog `6677`, download
`9754`, filename `DDW_PCA2419_2011_MDDS with UI.xlsx`. Acquire it without
manual renaming or silently replacing prior evidence:

```bash
uv run --project backend python scripts/acquire_bhayli_census_workbook.py
```

The script downloads only from the fixed HTTPS Census of India resource,
rejects redirects outside the official Census hosts, enforces a 100 MiB limit,
checks the XLSX ZIP structure and CRCs, and refuses to overwrite either an
existing workbook or provenance sidecar. It writes the original bytes under
`data/raw/bhayli_census_2011/` (ignored by Git) and a neighbouring
`.provenance.json` containing retrieval time, final URL, byte count, and
SHA-256.

A successful acquisition is not a verified population extraction. It does not
prove that a particular worksheet row is Ward 26, and it does not establish
that the 2011 ward polygon matches the project's study circle. Those remain
separate validation gates. Do not copy values from secondary websites into the
crosswalk.


## Verified official Bhayli Ward 26 extraction — 12 December 2026

The official ORGI workbook was acquired successfully (HTTP 200; XLSX ZIP integrity passed) through workflow run [49002803783](https://github.com/bhavyatuhin/wfeo/actions/runs/49002803783). The unique row is sheet `EB-2419`, row 270, with header row 1. The exact source identifiers match state 24, district 486, subdistrict 03898, town 802596 and Ward 0026 (Bhayli OG; Rural MDDS 519925).

Verified 2011 Census values from the named PCA headers:

- Households: **1,929**
- Population: **8,750** (male **4,553**, female **4,197**; arithmetic closes)
- Children aged 0–6: **869**
- Literate: **6,969**; illiterate: **1,781**
- Workers: **3,682**

The structured extract is `data/validation/bhayli_census_2011_ward26_verified_extract.csv`; workbook checksum, source row, retrieval and artifact details are in `data/validation/bhayli_census_2011_ward26_provenance.json`. The original XLSX and raw 94-column row are preserved in workflow artifact 16629235346 until 11 January 2027.

**Spatial gate remains open:** the Census ward boundary is not yet acquired or reconciled with the project study circle. These are verified 2011 ward totals, not a current estimate and not a population benchmark for the study circle until the boundary crosswalk is completed.


## Boundary candidate audit — 12 December 2026

A public third-party Vadodara municipal-ward GeoJSON was reviewed as a possible boundary lead: https://github.com/yashveeeeeeer/india-geodata/blob/main/data/urban/municipal-boundaries/vadodara/vardodara_wards.geojson. The catalogue describes municipal ward boundaries from mixed municipal sources with unverified reference dates; the file contains 12 ward features. It does not carry the ORGI Census Ward 0026 identifier or prove a 2011 boundary vintage. It is therefore **not accepted** as the Bhayli Census Ward 26 polygon and must not be spatially joined to the 8,750 Census count. The required boundary must be sourced from ORGI Map Division or an authoritative, code-matched 2011 ward map.


## Official ward-map source lead

The ORGI Digital Library catalogue identifies the official **Census of India 2011, Gujarat, Series 25, Part XII-A, District Census Handbook: Vadodara** (catalog 398; Directorate of Census Operations, Gujarat; 2015) as the Village and Town Directory volume. The companion Part XII-B volume (catalog 399) is the PCA volume. These are authoritative source leads for town maps and administrative context, but no Bhayli Ward 0026 polygon has yet been extracted or georeferenced from them. The Part XII-A PDF download endpoint was not accessible in the current remote retrieval session. Do not substitute the 12-feature third-party municipal ward dataset or infer a ward boundary from a centroid. Next gate: acquire the Part XII-A map plates or an ORGI Map Division vector/map export, identify the exact Bhayli (OG) Ward 0026 outline, and georeference it with documented control points and residual error before overlaying the project study circle.


## Remote-only boundary status — 13 December 2026

The official ORGI Vadodara District Census Handbook Part XII-A catalog (ID 398) lists the 2015 Village and Town Directory volume and its official PDF resource. ORGI Map Division describes its responsibility for administrative maps at town and village levels. These confirm an official route to the historical ward map; they do not provide a polygon in this repository. The PDF download endpoint did not return a retrievable document in this remote session, so no map plate has been inspected, digitised or georeferenced. The next valid boundary artifact must carry the Ward 0026 identifier or be georeferenced to the exact ORGI map plate with documented control points and residual errors. The project circle remains a separate analytic boundary.

## Additional official map-source resolution — 13 December 2026

The Vadodara District Administration's official document page links directly to the Census of India 2011 Vadodara District Census Handbook Part XII-A PDF:

- District administration document page: https://vadodara.nic.in/document/census-2011-handbook-vadodara/
- Linked ORGI PDF: https://censusindia.gov.in/2011census/dchb/DCHB_A/24/2419_PART_A_DCHB_VADODARA.pdf
- ORGI Digital Library record: catalog 398, DH_2011_2419_PART_A_DCHB_VADODARA.
- ORGI also lists a 2011 Gujarat administrative-division map (catalog 1377), authored by the Map Division. This is a state administrative map lead, not a ward-26 boundary layer.

The official district page confirms the direct handbook resource, but the PDF endpoint returned an access error during remote retrieval. The document has therefore **not** been downloaded or visually inspected, and no ward map plate has been digitised. This improves the source trail but does not close the spatial gate. The required output remains an exact Ward 0026 outline with georeferencing control points and residual-error report, or an ORGI/municipal vector with an explicit census geocode and boundary vintage.


## Official Vadodara district handbook link re-check — 13 December 2026

The Vadodara District Administration's official document page links to the Census of India 2011 Vadodara District Census Handbook Part XII-A PDF:

- District administration page: https://vadodara.nic.in/document/census-2011-handbook-vadodara/
- Linked ORGI PDF: https://censusindia.gov.in/2011census/dchb/DCHB_A/24/2419_PART_A_DCHB_VADODARA.pdf
- ORGI Digital Library record: catalog 398, DH_2011_2419_PART_A_DCHB_VADODARA.
- ORGI PCA TV catalog 6677 independently identifies Bhayli (OG) Ward 0026, town code 802596, Rural MDDS 519925; the PCA C.D. Block catalog 41164 also lists the same ward code.

The district administration page confirms the official download link, but the PDF endpoint returned an access error in remote retrieval. The PDF has not been downloaded or visually inspected, and no ward map plate has been digitised. This strengthens the source trail but does not close the spatial gate. The required output remains the exact Ward 0026 outline with documented georeferencing control points and residual error, or an authoritative vector with explicit census geocode and boundary vintage.


## ORGI digital ward-map production evidence — 13 December 2026

A further official ORGI cartography source has been identified: the Census Digital Library record **“Preparation of Ward Maps in Digital Format”** (catalog 42621; resource ID ORGI_PPT_2011_40). The official Census of India 2011 cartography presentation describes creation of shapefiles for all towns and georeferenced town-level census maps; it also illustrates a digitised ward map. The official Census in Brief / RGI-NSDI presentation specifically describes Census 2011 town-level ward-boundary GIS data as an available database level. These documents establish that ORGI's Census 2011 mapping programme included digital town/ward cartography and provide a more precise route for a request to the Map Division or the relevant Director of Census Operations.

Sources:
- ORGI Digital Library, catalog 42621: https://censusindia.gov.in/nada/index.php/catalog/42621
- ORGI Census of India 2011 cartography presentation, catalog 42614: https://censusindia.gov.in/nada/index.php/catalog/42614
- Official Census data portal / Digital Library: https://censusindia.gov.in/census.website/en/data

**Important limitation:** these national-level materials do not themselves contain or expose a Bhayli Ward 0026 polygon. No Bhayli map sheet/vector has been downloaded, no ward geometry has been verified, and the spatial gate remains open. Next request should explicitly seek the 2011 Vadodara town ward map/digital GIS record keyed to town code 802596 and Ward 0026 (Rural MDDS 519925), not a generic municipal ward layer.


## ORGI confirms town-level ward-boundary GIS database — 13 December 2026

A stronger primary-source confirmation was located in ORGI's Census of India 2011 / RGI-NSDI presentation (Digital Library catalog 42614, PDF resource 46282). Its “GIS Databases Available” slide explicitly lists **“Town Showing ward boundary”** as an available GIS database level. This confirms that the official 2011 GIS programme includes town ward-boundary data, rather than merely describing a general digital-mapping initiative.

- ORGI presentation: https://censusindia.gov.in/nada/index.php/catalog/42614
- Direct official PDF resource: https://censusindia.gov.in/nada/index.php/catalog/42614/download/46282/Census%20of%20India%202011-Indian%20Census%20in%20Brief.pdf
- Official PCA TV ward row: https://censusindia.gov.in/nada/index.php/catalog/6677

**Acquisition target is now precise:** request the town ward-boundary GIS record for Vadodara (M Corp. + OG), town code 802596, ward 0026, Rural MDDS 519925, from ORGI/Directorate of Census Operations Gujarat. The official presentation confirms that this data level exists in the programme, but does not itself provide the specific Bhayli polygon. The vector/map sheet has not been acquired, georeferenced or overlaid; spatial acceptance remains open. Do not substitute the current municipal ward layer or use the whole Vadodara town geometry as a proxy.
