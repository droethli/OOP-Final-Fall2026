"""Trail search and route selection rules."""

from abc import ABC, abstractmethod


class SortStrategy(ABC):
    @abstractmethod
    def sort(self, trails):
        """Order a collection of trails."""


class FeaturedSort(SortStrategy):
    def sort(self, trails):
        return list(trails)


class ShortestSort(SortStrategy):
    def sort(self, trails):
        return sorted(trails, key=lambda trail: trail.distance_miles)


class LeastClimbSort(SortStrategy):
    def sort(self, trails):
        return sorted(trails, key=lambda trail: trail.elevation_gain_feet)


SORT_OPTIONS = {
    "featured": FeaturedSort(),
    "shortest": ShortestSort(),
    "least-climb": LeastClimbSort(),
}


class TrailCatalog:
    """Coordinates repository results and selected sorting behavior."""

    def __init__(self, repository):
        self.repository = repository

    def find(self, query="", difficulty="all", sort="featured"):
        needle = query.casefold()
        trails = [
            trail for trail in self.repository.all()
            if (not needle or needle in trail.name.casefold()
                or needle in trail.region.casefold()
                or needle in trail.park.casefold())
            and (difficulty == "all" or trail.difficulty == difficulty)
        ]
        return SORT_OPTIONS.get(sort, SORT_OPTIONS["featured"]).sort(trails)

    def get(self, slug):
        return self.repository.get(slug)
