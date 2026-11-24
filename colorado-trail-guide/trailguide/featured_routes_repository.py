"""Adapter + repository for sourced, complete COTREX featured hiking routes.

Unlike GIS trail segments, these are published route itineraries with a total
route length, ascent, difficulty, and route shape. Our curated metadata is not
a live feed of closures or trail conditions.
"""

import json
from pathlib import Path
from typing import Any

from .factory import TrailFactory
from .models import Trail
from .repository import TrailRepository

DEFAULT_FEATURED_ROUTES_PATH = (
    Path(__file__).resolve().parent / "data" / "featured_hiking_routes.json"
)


class FeaturedHikingRouteAdapter:
    """Convert published COTREX featured-route metadata into Trail objects."""

    @staticmethod
    def adapt(record: dict[str, Any]) -> Trail:
        """Reject records without hiking permission or a route source."""
        if record.get("hiking_allowed") != "yes":
            raise ValueError("Featured route must explicitly permit hiking")
        url = record.get("source_url")
        if not isinstance(url, str) or not url.startswith(
            "https://trails.colorado.gov/routes/"
        ):
            raise ValueError(
                "Featured route needs its COTREX route source URL")
        if record.get("data_type") != "complete_hiking_route":
            raise ValueError("Expected a published complete hiking route")
        return TrailFactory.create(record)


class FeaturedHikingRouteRepository(TrailRepository):
    """Load a curated set of sourced route itineraries from local JSON."""

    def __init__(self, path: Path | None = None):
        self.path = Path(
            path) if path is not None else DEFAULT_FEATURED_ROUTES_PATH
        self._trails: list[Trail] | None = None
        self._by_slug: dict[str, Trail] = {}

    def _load(self) -> None:
        if self._trails is not None:
            return
        with self.path.open("r", encoding="utf-8") as stream:
            records = json.load(stream)
        if not isinstance(records, list):
            raise ValueError("Expected a list of featured hiking routes")
        trails = [FeaturedHikingRouteAdapter.adapt(
            record) for record in records]
        by_slug = {trail.slug: trail for trail in trails}
        if len(by_slug) != len(trails):
            raise ValueError("Featured route slugs must be unique")
        self._trails = trails
        self._by_slug = by_slug

    def all(self) -> list[Trail]:
        self._load()
        return list(self._trails or ())

    def get(self, slug: str) -> Trail | None:
        self._load()
        return self._by_slug.get(slug)
