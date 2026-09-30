"""Factory for creating trail domain objects."""

from typing import Any

from .models import Trail


class TrailFactory:
     """Create validated Trail objects from external data."""

    VALID_DIFFICULTIES = {"Easy", "Moderate", "Hard"}

    @staticmethod
    def create(data: dict[str, Any]) -> Trail:
        """Create a Trail object from dictionary data."""

        required_fields = {
            "slug",
            "name",
            "region",
            "park",
            "distance_miles",
            "elevation_gain_feet",
            "difficulty",
            "route_type",
            "description",
            "highlights",
            "theme",
        }

        missing = required_fields - data.keys()

        if missing:
            raise ValueError(
                f"Missing required trail fields: {sorted(missing)}"
            )

        if data["difficulty"] not in TrailFactory.VALID_DIFFICULTIES:
            raise ValueError(
                f"Invalid difficulty: {data['difficulty']}"
            )

        if data["distance_miles"] < 0:
            raise ValueError("Trail distance cannot be negative")

        if data["elevation_gain_feet"] < 0:
            raise ValueError("Elevation gain cannot be negative")

        return Trail(
            slug=data["slug"],
            name=data["name"],
            region=data["region"],
            park=data["park"],
            distance_miles=data["distance_miles"],
            elevation_gain_feet=data["elevation_gain_feet"],
            difficulty=data["difficulty"],
            route_type=data["route_type"],
            description=data["description"],
            highlights=tuple(data["highlights"]),
            theme=data["theme"],
        )