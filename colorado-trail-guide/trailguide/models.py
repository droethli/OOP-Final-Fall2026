"""Objects representing the application's domain."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Trail:
    slug: str
    name: str
    region: str
    park: str
    distance_miles: float
    elevation_gain_feet: int
    difficulty: str
    route_type: str
    description: str
    highlights: tuple[str, ...]
    theme: str

    @property
    def distance_label(self):
        return f"{self.distance_miles:g} mi"

    @property
    def elevation_label(self):
        return f"{self.elevation_gain_feet:,} ft"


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
