"""Composite repository for route itineraries and individual GIS segments."""

from collections.abc import Iterable

from .models import Trail
from .repository import TrailRepository


class CombinedTrailRepository(TrailRepository):
    """Combine data sources while keeping their types, IDs and facts distinct.

    Featured complete routes appear first. Segment records still remain
    searchable. Duplicate slugs are rejected rather than silently replacing
    one source's data with another source's data.
    """

    def __init__(self, repositories: Iterable[TrailRepository]):
        self.repositories = tuple(repositories)
        self._trails: list[Trail] | None = None
        self._by_slug: dict[str, Trail] = {}

    def _load(self) -> None:
        if self._trails is not None:
            return
        trails: list[Trail] = []
        by_slug: dict[str, Trail] = {}
        for repository in self.repositories:
            for trail in repository.all():
                if trail.slug in by_slug:
                    raise ValueError(f"Duplicate trail slug: {trail.slug}")
                trails.append(trail)
                by_slug[trail.slug] = trail
        self._trails = trails
        self._by_slug = by_slug

    def all(self) -> list[Trail]:
        self._load()
        return list(self._trails or ())

    def get(self, slug: str) -> Trail | None:
        self._load()
        return self._by_slug.get(slug)
