
"""Unit tests for TrailFactory creation and validation."""

import unittest
from typing import Any

from trailguide.factory import TrailFactory
from trailguide.models import Trail


class TrailFactoryTests(unittest.TestCase):
    """Verify trail creation and input validation."""

    def setUp(self) -> None:
        """Prepare valid trail data for each test."""
        self.data: dict[str, Any] = {
            "slug": "test-trail",
            "name": "Test Trail",
            "region": "Grand Junction",
            "park": "Test Park",
            "distance_miles": 5.0,
            "elevation_gain_feet": 500,
            "difficulty": "Moderate",
            "route_type": "Loop",
            "description": "A test hiking trail.",
            "highlights": ["Scenic views", "Wildlife"],
            "theme": "desert",
        }

    def test_valid_trail(self) -> None:
        """Create a valid Trail object."""
        trail = TrailFactory.create(self.data)

        self.assertIsInstance(trail, Trail)
        self.assertEqual(trail.slug, "test-trail")
        self.assertEqual(trail.name, "Test Trail")
        self.assertEqual(trail.distance_miles, 5.0)
        self.assertEqual(trail.elevation_gain_feet, 500)
        self.assertEqual(trail.difficulty, "Moderate")
        self.assertEqual(
            trail.highlights,
            ("Scenic views", "Wildlife"),
        )

    def test_missing_required_field(self) -> None:
        """Reject records missing a required field."""
        del self.data["name"]

        with self.assertRaisesRegex(
            ValueError, "Missing required trail fields"
        ):
            TrailFactory.create(self.data)

    def test_invalid_slug(self) -> None:
        """Reject empty and non-string slugs."""
        for slug in ("", "   ", None, 123):
            with self.subTest(slug=slug):
                self.data["slug"] = slug

                with self.assertRaisesRegex(
                    ValueError,
                    "Trail slug must be a nonempty string",
                ):
                    TrailFactory.create(self.data)

    def test_invalid_name(self) -> None:
        """Reject empty and non-string names."""
        for name in ("", "   ", None, 123):
            with self.subTest(name=name):
                self.data["name"] = name

                with self.assertRaisesRegex(
                    ValueError,
                    "Trail name must be a nonempty string",
                ):
                    TrailFactory.create(self.data)

    def test_invalid_difficulty(self) -> None:
        """Reject unsupported difficulty ratings."""
        self.data["difficulty"] = "Extreme"

        with self.assertRaisesRegex(
            ValueError, "Invalid difficulty"
        ):
            TrailFactory.create(self.data)

    def test_negative_distance(self) -> None:
        """Reject negative trail distances."""
        self.data["distance_miles"] = -5.0

        with self.assertRaisesRegex(
            ValueError, "Trail distance cannot be negative"
        ):
            TrailFactory.create(self.data)

    def test_negative_elevation(self) -> None:
        """Reject negative elevation gains."""
        self.data["elevation_gain_feet"] = -100

        with self.assertRaisesRegex(
            ValueError, "Elevation gain cannot be negative"
        ):
            TrailFactory.create(self.data)

    def test_unknown_measurements(self) -> None:
        """Preserve unknown measurements and difficulty."""
        self.data["distance_miles"] = None
        self.data["elevation_gain_feet"] = None
        self.data["difficulty"] = None
        self.data["highlights"] = None

        trail = TrailFactory.create(self.data)

        self.assertIsNone(trail.distance_miles)
        self.assertIsNone(trail.elevation_gain_feet)
        self.assertIsNone(trail.difficulty)
        self.assertEqual(trail.highlights, ())


if __name__ == "__main__":
    unittest.main()
