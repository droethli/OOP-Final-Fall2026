#!/usr/bin/env python3
"""Download a statewide inventory of Colorado trail *segments* from COTREX.

Source: Colorado Parks and Wildlife, COTREX Trails Populated 2026 GIS layer.
This is not a verified list of complete hiking routes. Review access and
conditions with the land manager before using any trail.

Usage (from your trail guide project root):
    python3 import_cotrex_trails.py
    python3 import_cotrex_trails.py --output-dir trailguide/data

Outputs:
    cotrex_all_named_segments.json      All named segments, including non-hiking.
    cotrex_hiking_segments.json         Named segments explicitly marked hiking=yes.
    cotrex_import_summary.json          Counts and raw hiking status distribution.

No third-party Python packages are needed.
"""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LAYER = (
    "https://services5.arcgis.com/ttNGmDvKQA7oeDQ3/arcgis/rest/services/"
    "COTREX_Trails_Populated_2026/FeatureServer/54"
)
QUERY_URL = LAYER + "/query"
ATTRIBUTES = [
    "OBJECTID", "feature_id", "name", "name_1", "name_2", "name_3",
    "hiking", "length_mi_rounded", "manager", "surface", "access",
    "seasonality", "trail_num", "url",
]
YES_VALUES = {"yes", "y", "true", "1", "allowed", "permitted", "open"}
NO_VALUES = {"no", "n", "false", "0", "prohibited", "not allowed", "closed"}
BATCH_SIZE = 300


def api_query(**params):
    params["f"] = "json"
    # Send large object-ID batches in a POST body, not a long GET URL.
    payload = urlencode(params).encode("utf-8")
    for attempt in range(5):
        try:
            req = Request(
                QUERY_URL,
                data=payload,
                headers={
                    "User-Agent": "ColoradoTrailGuideStudentProject/1.0",
                    "Content-Type": "application/x-www-form-urlencoded",
                },
                method="POST",
            )
            with urlopen(req, timeout=90) as response:
                result = json.load(response)
            if "error" in result:
                raise ValueError("ArcGIS API error: " + str(result["error"]))
            return result
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            if attempt == 4:
                raise RuntimeError(f"COTREX request failed: {exc}") from exc
            time.sleep(2 ** attempt)
    raise RuntimeError("COTREX requests failed")


def hiking_status(value):
    value = str(value or "").strip().lower()
    if value in YES_VALUES:
        return "yes"
    if value in NO_VALUES:
        return "no"
    return "unknown"


def slugify(name, object_id):
    base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return f"{base or 'trail'}-{object_id}"


def make_segment(attributes):
    name = next(
        (str(attributes[k]).strip() for k in ("name", "name_1", "name_2", "name_3")
         if attributes.get(k) and str(attributes[k]).strip()),
        None,
    )
    if not name:
        return None

    oid = attributes["OBJECTID"]
    hiking = hiking_status(attributes.get("hiking"))
    length = attributes.get("length_mi_rounded")

    # Some fields used by the existing TrailFactory are left null rather than
    # inventing difficulty, route type, elevation gain, region, or park.
    return {
        "slug": slugify(name, oid),
        "name": name,
        "region": None,
        "park": None,
        "distance_miles": float(length) if length is not None else None,
        "elevation_gain_feet": None,
        "difficulty": None,
        "route_type": None,
        "description": None,
        "highlights": [],
        "theme": None,
        "source": "Colorado Parks and Wildlife / COTREX",
        "source_object_id": oid,
        "source_feature_id": attributes.get("feature_id"),
        "source_layer": LAYER,
        "source_url": attributes.get("url"),
        "data_type": "trail_segment_not_complete_hiking_route",
        "hiking_allowed": hiking,
        "hiking_raw": attributes.get("hiking"),
        "manager": attributes.get("manager"),
        "surface": attributes.get("surface"),
        "access": attributes.get("access"),
        "seasonality": attributes.get("seasonality"),
        "trail_number": attributes.get("trail_num"),
    }


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(path.suffix + ".tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(value, file, ensure_ascii=False, indent=2)
        file.write("\n")
    temp_path.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="trailguide/data")
    parser.add_argument("--limit", type=int, default=None,
                        help="Download only the first N segments (for a quick test)")
    args = parser.parse_args()

    print("Fetching trail IDs from the Colorado COTREX GIS service...", flush=True)
    result = api_query(where="1=1", returnIdsOnly="true")
    ids = sorted(result.get("objectIds") or [])
    if not ids:
        sys.exit("No IDs returned by COTREX; check the data service or internet access")
    if args.limit is not None:
        ids = ids[:args.limit]
    print(f"Downloading {len(ids):,} trail features in batches of {BATCH_SIZE}...")

    all_named = []
    statuses = Counter()
    discarded_unnamed = 0
    for offset in range(0, len(ids), BATCH_SIZE):
        batch = ids[offset:offset + BATCH_SIZE]
        data = api_query(
            objectIds=",".join(map(str, batch)),
            outFields=",".join(ATTRIBUTES),
            returnGeometry="false",
        )
        for feature in data.get("features", []):
            attrs = feature.get("attributes", {})
            statuses[str(attrs.get("hiking"))] += 1
            record = make_segment(attrs)
            if record is None:
                discarded_unnamed += 1
                continue
            all_named.append(record)
        print(f"  {min(offset + BATCH_SIZE, len(ids)):,}/{len(ids):,}", end="\r", flush=True)

    by_id = {trail["source_object_id"]: trail for trail in all_named}
    all_named = [by_id[k] for k in sorted(by_id)]
    hiking = [trail for trail in all_named if trail["hiking_allowed"] == "yes"]

    out = Path(args.output_dir)
    write_json(out / "cotrex_all_named_segments.json", all_named)
    write_json(out / "cotrex_hiking_segments.json", hiking)
    summary = {
        "source": LAYER,
        "note": "Trails are GIS segments, not verified full hikes. 'unknown' hiking status is not a denial or permission.",
        "features_requested": len(ids),
        "named_segments": len(all_named),
        "explicitly_hiking_permitted_named_segments": len(hiking),
        "unnamed_skipped": discarded_unnamed,
        "raw_hiking_field_values": dict(statuses.most_common()),
    }
    write_json(out / "cotrex_import_summary.json", summary)
    print("\nDone!")
    print(json.dumps(summary, indent=2))
    print(f"Saved JSON files in {out.resolve()}")
    print("CAUTION: Do not overwrite your app's existing trails.json without adapting TrailFactory.")


if __name__ == "__main__":
    main()
