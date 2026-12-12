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
