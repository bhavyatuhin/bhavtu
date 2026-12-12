#!/usr/bin/env python3
"""Query ASF Sentinel-1 metadata around dated 2026 Bhayli waterlogging reports.

The reports provide area-level context, not road coordinates or measured flood
depth. This script inventories acquisition metadata only; it does not classify
floodwater or infer road passability.
"""
from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from shapely.geometry import shape

ROOT = Path(__file__).resolve().parents[1]
BOUNDARY_PATH = ROOT / "data/boundaries/bhayli_study_area.geojson"
OUTPUT_PATH = ROOT / "data/raw/bhayli/sentinel1_catalog_2026_july_context.json"
SEARCH_ENDPOINT = "https://api.daac.asf.alaska.edu/services/search/param"
START = "2026-07-17T00:00:00Z"
END = "2026-08-08T23:59:59Z"
REPORTED_LOCAL_DATES = ("2026-07-24", "2026-07-31")
GRD_LEVELS = "GRD_HD,GRD_MD,GRD_MS,GRD_FD"


def load_boundary_wkt() -> tuple[str, dict[str, object]]:
    data = json.loads(BOUNDARY_PATH.read_text(encoding="utf-8"))
    features = data.get("features", [])
    if len(features) != 1 or not features[0].get("geometry"):
        raise ValueError("Expected exactly one Bhayli project-boundary feature.")
    geometry = shape(features[0]["geometry"])
    if geometry.geom_type != "Polygon":
        raise ValueError(f"Expected Polygon boundary, got {geometry.geom_type}.")
    if not geometry.is_valid:
        geometry = geometry.buffer(0)
    simplified = geometry.simplify(0.00001, preserve_topology=True)
    ring = list(simplified.exterior.coords)
    if ring[0] != ring[-1]:
        ring.append(ring[0])
    wkt = "POLYGON((" + ",".join(f"{x:.7f} {y:.7f}" for x, y in ring) + "))"
    return wkt, {
        "source_boundary": str(BOUNDARY_PATH.relative_to(ROOT)),
        "source_boundary_sha256": hashlib.sha256(BOUNDARY_PATH.read_bytes()).hexdigest(),
        "source_geometry_type": geometry.geom_type,
        "source_vertex_count": len(geometry.exterior.coords),
        "query_vertex_count": len(ring),
        "simplification_tolerance_degrees": 0.00001,
        "query_geometry_sha256": hashlib.sha256(wkt.encode("utf-8")).hexdigest(),
    }


def query_catalogue(wkt: str) -> dict[str, object]:
    parameters = {
        "dataset": "SENTINEL-1",
        "beamMode": "IW",
        "processingLevel": GRD_LEVELS,
        "start": START,
        "end": END,
        "intersectsWith": wkt,
        "output": "geojson",
        "maxResults": 500,
    }
    url = SEARCH_ENDPOINT + "?" + urlencode(parameters)
    request = Request(
        url,
        headers={
            "Accept": "application/geo+json, application/json",
            "User-Agent": "R-ACCESS-WFEO-Bhayli-Sentinel1-2026/1.0",
        },
    )
    with urlopen(request, timeout=120) as response:
        payload = json.loads(response.read().decode("utf-8"))
        status = int(response.status)
    records = []
    for feature in payload.get("features", []):
        properties = feature.get("properties") or {}
        start_time = properties.get("startTime")
        local_date = None
        if start_time:
            timestamp = datetime.fromisoformat(start_time.replace("Z", "+00:00"))
            local_date = timestamp.astimezone(ZoneInfo("Asia/Kolkata")).date().isoformat()
        records.append({
            "scene_name": properties.get("sceneName"),
            "file_name": properties.get("fileName"),
            "start_time_utc": start_time,
            "start_date_india": local_date,
            "stop_time_utc": properties.get("stopTime"),
            "platform": properties.get("platform"),
            "beam_mode": properties.get("beamModeType"),
            "processing_level": properties.get("processingLevel"),
            "polarization": properties.get("polarization"),
            "flight_direction": properties.get("flightDirection"),
            "path_number": properties.get("pathNumber"),
            "frame_number": properties.get("frameNumber"),
            "bytes": properties.get("bytes"),
            "md5sum": properties.get("md5sum"),
            "download_url": properties.get("url"),
        })
    return {
        "http_status": status,
        "request_parameters": {
            key: value for key, value in parameters.items() if key != "intersectsWith"
        },
        "records": records,
    }


def main() -> None:
    wkt, boundary = load_boundary_wkt()
    print("Querying ASF Sentinel-1 catalogue for 2026 Bhayli report context.")
    result = query_catalogue(wkt)
    records = result["records"]
    identifiers = [row.get("scene_name") or row.get("file_name") for row in records]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError("ASF returned duplicate scene identifiers.")
    counts = {
        day: sum(row.get("start_date_india") == day for row in records)
        for day in REPORTED_LOCAL_DATES
    }
    output = {
        "study_id": "bhayli",
        "catalogue_provider": "NASA Alaska Satellite Facility DAAC",
        "catalogue_endpoint": SEARCH_ENDPOINT,
        "retrieved_utc": datetime.now(UTC).isoformat(),
        "dataset": "Sentinel-1",
        "beam_mode_filter": "IW",
        "processing_level_filter": GRD_LEVELS,
        "boundary": boundary,
        "report_contexts": {
            "bhayli_evacuation_report": {
                "source_url": (
                    "https://timesofindia.indiatimes.com/city/vadodara/"
                    "rain-takes-a-breather-in-vadodara/articleshow/132613921.cms"
                ),
                "publication_date": "2026-07-25",
                "reported_action_date": "2026-07-24",
                "interpretation": (
                    "Article says VMC evacuated 24 people from waterlogged areas in Bhayli "
                    "on Friday; no street coordinates, measured depth or road closure are supplied."
                ),
            },
            "bhayli_pump_deployment_report": {
                "source_url": (
                    "https://timesofindia.indiatimes.com/city/vadodara/"
                    "rain-returns-emergency-response-mitigates-pain/articleshow/132776382.cms"
                ),
                "publication_date": "2026-08-01",
                "reported_action_date": "2026-07-31",
                "interpretation": (
                    "Article says VMC deployed pumps in Bhayli and Bil where stormwater "
                    "drainage was incomplete; no pump coordinates or road passability "
                    "observations are supplied."
                ),
            },
        },
        "search_window_utc": {"start": START, "end": END},
        "search_result": result,
        "reported_action_date_acquisition_counts_india": counts,
        "unique_scene_count": len(set(identifiers)),
        "status": "catalogue_inventory_only_no_imagery_downloaded_or_classified",
        "limitations": [
            "The reports identify area-level municipal actions, not exact flooded road "
            "segments or event polygons.",
            "A scene footprint intersecting the study area does not establish water detection.",
            "No imagery is downloaded, calibrated, terrain-corrected or classified by this script.",
            "No road depth, velocity, closure or passability is inferred from catalogue metadata.",
            "A satellite non-detection is not proof that a road was dry; urban SAR omission "
            "and overpass timing remain important.",
        ],
    }
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(output, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "output": str(OUTPUT_PATH.relative_to(ROOT)),
        "unique_scenes": output["unique_scene_count"],
        "reported_action_date_acquisition_counts_india": counts,
    }, indent=2))


if __name__ == "__main__":
    main()
