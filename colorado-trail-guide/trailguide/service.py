"""Trail search, filters and swappable sorting strategies."""

from abc import ABC, abstractmethod

from .models import Trail
from .repository import TrailRepository


class SortStrategy(ABC):
    @abstractmethod
    def sort(self, trails: list[Trail]) -> list[Trail]:
        """Order a collection of routes and trail segments."""


class FeaturedSort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        return list(trails)


class ShortestSort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        return sorted(
            trails, key=lambda t: (
                t.distance_miles is None,
                t.distance_miles if t.distance_miles is not None else 0,
            ),
        )


class LongestSort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        return sorted(
            trails, key=lambda t: (
                t.distance_miles is None,
                -(t.distance_miles if t.distance_miles is not None else 0),
            ),
        )


class LeastClimbSort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        return sorted(
            trails,
            key=lambda t: (
                t.elevation_gain_feet is None,
                t.elevation_gain_feet
                if t.elevation_gain_feet is not None else 0,
            ),
        )


class MostClimbSort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        return sorted(
            trails,
            key=lambda t: (
                t.elevation_gain_feet is None,
                -(t.elevation_gain_feet
                  if t.elevation_gain_feet is not None else 0),
            ),
        )


class AlphabeticalSort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        return sorted(trails, key=lambda t: t.name.casefold())


class DifficultySort(SortStrategy):
    def sort(self, trails: list[Trail]) -> list[Trail]:
        order: dict[str | None, int] = {
            "Easy": 0,
            "Moderate": 1,
            "Hard": 2,
        }
        return sorted(
            trails,
            key=lambda t: (
                order.get(t.difficulty, 3),
                t.name.casefold(),
            ),
        )


SORT_OPTIONS: dict[str, SortStrategy] = {
    "featured": FeaturedSort(),
    "shortest": ShortestSort(),
    "longest": LongestSort(),
    "least-climb": LeastClimbSort(),
    "most-climb": MostClimbSort(),
    "name": AlphabeticalSort(),
    "difficulty": DifficultySort(),
}


class TrailCatalog:
    """Coordinates the repository, its filters, and sorting strategy."""

    def __init__(self, repository: TrailRepository):
        self.repository = repository

    def find(
        self,
        query: str = "",
        difficulty: str = "all",
        sort: str = "featured",
        kind: str = "all",
        route_type: str = "all",
    ) -> list[Trail]:
        """Search combined routes and segments without inventing missing facts.

        kind: all, route (non-segment), segment
        route_type: all or a documented route shape such as Loop/Out & Back
        """
        needle = query.strip().casefold()
        trails = [
            t for t in self.repository.all()
            if (not needle or any(
                needle in (value or "").casefold()
                for value in (t.name, t.region, t.park, t.manager)
            ))
            and (
                difficulty == "all" or t.difficulty == difficulty
                or (difficulty == "Unknown" and t.difficulty is None)
            )
            and (kind == "all" or (kind == "segment") == t.is_segment)
            and (route_type == "all" or t.route_type == route_type)
        ]
        return SORT_OPTIONS.get(sort, SORT_OPTIONS["featured"]).sort(trails)

    def summary(self) -> dict[str, object]:
        """Counts and supported route shapes for the filter controls."""
        trails = self.repository.all()
        route_types = sorted({
            trail.route_type for trail in trails
            if trail.is_route and trail.route_type
        })
        return {
            "routes": sum(t.is_route for t in trails),
            "segments": sum(t.is_segment for t in trails),
            "route_types": route_types,
        }

    def get(self, slug: str) -> Trail | None:
        return self.repository.get(slug)
