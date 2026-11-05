"""Objects representing the application's domain."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Trail:
    """A complete example hike or a COTREX trail segment.

    Real GIS records may lack route distance, elevation gain and difficulty.
    Those values remain None rather than being invented.
    """

    slug: str
    name: str
    region: str | None
    park: str | None
    distance_miles: float | None
    elevation_gain_feet: int | None
    difficulty: str | None
    route_type: str | None
    description: str | None
    highlights: tuple[str, ...]
    theme: str | None
    source: str | None = None
    source_url: str | None = None
    data_type: str | None = None
    manager: str | None = None

    @property
    def distance_label(self) -> str:
        return (f"{self.distance_miles:g} mi"
                if self.distance_miles is not None else "Not available")

    @property
    def elevation_label(self) -> str:
        return (f"{self.elevation_gain_feet:,} ft"
                if self.elevation_gain_feet is not None else "Not available")

    @property
    def difficulty_label(self) -> str:
        return self.difficulty or "Not rated"

    @property
    def is_segment(self) -> bool:
        return self.data_type == "trail_segment_not_complete_hiking_route"

    @property
    def is_route(self) -> bool:
        return self.data_type == "complete_hiking_route"


@dataclass(frozen=True)
class Review:
    """Future extension point for user-written trail reviews."""

    trail_slug: str
    author_id: str
    rating: int
    text: str


@dataclass(frozen=True)
class User:
    """Future extension point for accounts and saved trails."""

    id: str
    display_name: str
