"""Factory for creating trail domain objects."""

from typing import Any

from .models import Trail


class TrailFactory:
    """Create validated Trail objects from external data."""

    VALID_DIFFICULTIES = {"Easy", "Moderate", "Hard"}
    REQUIRED_FIELDS = {
        "slug", "name", "region", "park", "distance_miles",
        "elevation_gain_feet", "difficulty", "route_type", "description",
        "highlights", "theme",
    }

    @staticmethod
    def create(data: dict[str, Any]) -> Trail:
        """Build a Trail; optional source measurements can be unknown."""
        missing = TrailFactory.REQUIRED_FIELDS - data.keys()
        if missing:
            raise ValueError(
                f"Missing required trail fields: {sorted(missing)}"
            )

        if not isinstance(data["slug"], str) or not data["slug"].strip():
            raise ValueError("Trail slug must be a nonempty string")
        if not isinstance(data["name"], str) or not data["name"].strip():
            raise ValueError("Trail name must be a nonempty string")

        difficulty = data["difficulty"]
        if (
            difficulty is not None
            and difficulty not in TrailFactory.VALID_DIFFICULTIES
        ):
            raise ValueError(f"Invalid difficulty: {difficulty}")

        distance = data["distance_miles"]
        if distance is not None and distance < 0:
            raise ValueError("Trail distance cannot be negative")

        elevation = data["elevation_gain_feet"]
        if elevation is not None and elevation < 0:
            raise ValueError("Elevation gain cannot be negative")

        return Trail(
            slug=data["slug"],
            name=data["name"],
            region=data["region"],
            park=data["park"],
            distance_miles=distance,
            elevation_gain_feet=elevation,
            difficulty=difficulty,
            route_type=data["route_type"],
            description=data["description"],
            highlights=tuple(data["highlights"] or ()),
            theme=data["theme"],
            source=data.get("source"),
            source_url=data.get("source_url"),
            data_type=data.get("data_type"),
            manager=data.get("manager"),
        )
