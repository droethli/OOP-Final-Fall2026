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