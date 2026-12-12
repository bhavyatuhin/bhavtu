#!/usr/bin/env python3
"""Measure OSM road metadata coverage, not physical road condition."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
STUDIES = {
    "savar": {
        "path": "data/processed/savar/transport_network/savar_roads_buffer_2km.geojson",
        "processed_utc": "2026-12-08T20:54:57.353835+00:00",
    },
    "bhayli": {
        "path": "data/processed/bhayli/transport_network/bhayli_roads_buffer_2km.geojson",
        "processed_utc": "2026-12-11T13:46:34.179221+00:00",
    },
}
FIELDS = ("surface", "smoothness", "tracktype", "width", "condition", "maxspeed", "lanes")


def audit_features(study_id: str, features: list[dict[str, Any]]) -> dict[str, Any]:
    count = len(features)
    if count == 0:
        raise ValueError(f"{study_id}: road dataset has no features")
    field_results: dict[str, Any] = {}
    for field in FIELDS:
        values: dict[str, int] = {}
        for feature in features:
            value = (feature.get("properties") or {}).get(field)
            if value is None or str(value).strip() == "":
                continue
            key = str(value)
            values[key] = values.get(key, 0) + 1
        tagged = sum(values.values())
        field_results[field] = {
            "tagged_count": tagged,
            "missing_count": count - tagged,
            "coverage_percent": round(tagged / count * 100, 3),
            "value_counts": dict(sorted(values.items(), key=lambda item: (-item[1], item[0]))),
        }
    return {
        "study_id": study_id,
        "road_segment_count": count,
        "fields": field_results,
        "interpretation": (
            "OSM attribute coverage only. Surface tags describe mapped surface material; "
            "they do not measure pavement condition, roughness, flood-time passability or safety."
        ),
    }


def run_audit() -> dict[str, Any]:
    results = []
    for study_id, config in STUDIES.items():
        path = ROOT / config["path"]
        data = json.loads(path.read_text(encoding="utf-8"))
        result = audit_features(study_id, data.get("features", []))
        result["source_file"] = config["path"]
        result["processed_utc"] = config["processed_utc"]
        results.append(result)
    return {
        "schema_version": 1,
        "audit_type": "osm_road_attribute_coverage",
        "status": "pass",
        "source": "OpenStreetMap regional PBF extracts",
        "attribution": "© OpenStreetMap contributors",
        "studies": results,
        "limitations": [
            "OSM is not an official pavement-condition inventory.",
            "Missing tags mean unknown, not poor or unsafe condition.",
            "A mapped surface type does not establish current maintenance or passability.",
            "No flood depth, road closure or observed road-condition measurements are included.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run_audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "status": result["status"],
                "studies": [
                    {
                        "study_id": row["study_id"],
                        "road_segment_count": row["road_segment_count"],
                        "surface_coverage_percent": row["fields"]["surface"]["coverage_percent"],
                        "condition_tagged": row["fields"]["condition"]["tagged_count"],
                    }
                    for row in result["studies"]
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
