"""Adapter + Repository for downloaded Colorado COTREX trail segments.

The COTREX download is GIS *segments* rather than verified hiking routes.
Fields absent from the source remain unknown; we do not infer ratings,
full-hike mileage, park, or elevation gain.
"""

import json
from pathlib import Path
from typing import Any

from .factory import TrailFactory
from .models import Trail
from .repository import TrailRepository

DEFAULT_COTREX_PATH = (
    Path(__file__).resolve().parent / "data" / "cotrex_hiking_segments.json"
)


class CotrexTrailAdapter:
    """Adapter pattern: translate COTREX GIS records to app Trail objects."""

    @staticmethod
    def adapt(record: dict[str, Any]) -> Trail:
        if record.get("hiking_allowed") != "yes":
            raise ValueError("Record is not explicitly hiking-permitted")

        # Do not reinterpret a GIS segment length as a complete hike length.
        # It is marked as a segment everywhere it is displayed.
        data = {
            "slug": record["slug"],
            "name": record["name"],
            "region": record.get("region"),
            "park": record.get("park"),
            "distance_miles": record.get("distance_miles"),
            "elevation_gain_feet": record.get("elevation_gain_feet"),
            "difficulty": record.get("difficulty"),
            "route_type": record.get("route_type"),
            "description": record.get("description"),
            "highlights": record.get("highlights") or [],
            "theme": record.get("theme"),
            "source": (record.get("source")
                       or "Colorado Parks and Wildlife / COTREX"),
            "source_url": record.get("source_url"),
            "data_type": "trail_segment_not_complete_hiking_route",
            "manager": record.get("manager"),
        }
        return TrailFactory.create(data)


class CotrexTrailRepository(TrailRepository):
    """Read the COTREX JSON once and reuse the indexed results."""

    def __init__(self, path: Path | None = None):
        self.path = Path(path) if path is not None else DEFAULT_COTREX_PATH
        self._trails: list[Trail] | None = None
        self._by_slug: dict[str, Trail] = {}

    def _load(self) -> None:
        if self._trails is not None:
            return
        with self.path.open("r", encoding="utf-8") as stream:
            records = json.load(stream)
        if not isinstance(records, list):
            raise ValueError("Expected a JSON list of COTREX records")

        trails = []
        for record in records:
            if record.get("hiking_allowed") == "yes":
                trails.append(CotrexTrailAdapter.adapt(record))
        self._trails = trails
        self._by_slug = {trail.slug: trail for trail in trails}

    def all(self) -> list[Trail]:
        self._load()
        return list(self._trails or ())

    def get(self, slug: str) -> Trail | None:
        self._load()
        return self._by_slug.get(slug)
