
"""Tests for repository validation and default data loading."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from trailguide.cotrex_repository import CotrexTrailRepository
from trailguide.featured_routes_repository import (
    DEFAULT_FEATURED_ROUTES_PATH,
    FeaturedHikingRouteAdapter,
    FeaturedHikingRouteRepository,
)
from trailguide.repository import JsonTrailRepository


class RepositoryValidationTests(unittest.TestCase):
    """Verify repository error handling and data loading."""

    def test_cotrex_invalid_json_structure(self) -> None:
        """Reject COTREX data that is not a JSON list."""
        with TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text("{}", encoding="utf-8")

            repository = CotrexTrailRepository(path)

            with self.assertRaisesRegex(
                ValueError,
                "Expected a JSON list of COTREX records",
            ):
                repository.all()

    def test_featured_invalid_data_type(self) -> None:
        """Reject records that are not complete hiking routes."""
        records = json.loads(
            DEFAULT_FEATURED_ROUTES_PATH.read_text(
                encoding="utf-8"
            )
        )

        record = records[0].copy()
        record["data_type"] = "trail_segment"

        with self.assertRaisesRegex(
            ValueError,
            "Expected a published complete hiking route",
        ):
            FeaturedHikingRouteAdapter.adapt(record)

    def test_featured_invalid_json_structure(self) -> None:
        """Reject featured route data that is not a list."""
        with TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text("{}", encoding="utf-8")

            repository = FeaturedHikingRouteRepository(path)

            with self.assertRaisesRegex(
                ValueError,
                "Expected a list of featured hiking routes",
            ):
                repository.all()

    def test_featured_duplicate_slugs(self) -> None:
        """Reject featured routes with duplicate identifiers."""
        records = json.loads(
            DEFAULT_FEATURED_ROUTES_PATH.read_text(
                encoding="utf-8"
            )
        )

        with TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"

            path.write_text(
                json.dumps([records[0], records[0]]),
                encoding="utf-8",
            )

            repository = FeaturedHikingRouteRepository(path)

            with self.assertRaisesRegex(
                ValueError,
                "Featured route slugs must be unique",
            ):
                repository.all()

    def test_default_json_repository(self) -> None:
        """Load the default bundled trail dataset."""
        repository = JsonTrailRepository()
        trails = repository.all()

        self.assertGreater(len(trails), 0)
        self.assertIn(
            "emerald-lake",
            [trail.slug for trail in trails],
        )


if __name__ == "__main__":
    unittest.main()
