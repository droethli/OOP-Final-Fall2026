
"""Unit tests demonstrating mocking and patching."""

import json
import unittest
from dataclasses import asdict
from pathlib import Path
from unittest.mock import create_autospec, patch

from trailguide.models import Trail
from trailguide.repository import (
    JsonTrailRepository,
    TrailRepository,
)
from trailguide.service import SORT_OPTIONS, TrailCatalog


class TrailMockingTests(unittest.TestCase):
    """Test application behavior using isolated dependencies."""

    def setUp(self) -> None:
        """Create sample trails and a mocked repository."""
        self.easy = Trail(
            slug="easy-trail",
            name="Easy Trail",
            region="Grand Junction",
            park="Test Park",
            distance_miles=2.0,
            elevation_gain_feet=200,
            difficulty="Easy",
            route_type="Loop",
            description="Easy test trail",
            highlights=(),
            theme="desert",
        )

        self.hard = Trail(
            slug="hard-trail",
            name="Hard Trail",
            region="Boulder",
            park="Test Park",
            distance_miles=8.0,
            elevation_gain_feet=1200,
            difficulty="Hard",
            route_type="Loop",
            description="Hard test trail",
            highlights=(),
            theme="mountain",
        )

        self.repository = create_autospec(
            TrailRepository,
            instance=True,
            spec_set=True,
        )

        self.repository.all.return_value = [
            self.easy,
            self.hard,
        ]

        self.catalog = TrailCatalog(self.repository)

    def test_mock_repository_filter(self) -> None:
        """Verify filtering using a mocked repository."""
        result = self.catalog.find(difficulty="Easy")

        self.assertEqual(result, [self.easy])
        self.repository.all.assert_called_once_with()

    def test_mock_existing_trail(self) -> None:
        """Verify delegation of an existing trail lookup."""
        self.repository.get.return_value = self.easy

        result = self.catalog.get("easy-trail")

        self.assertEqual(result, self.easy)
        self.repository.get.assert_called_once_with(
            "easy-trail"
        )

    def test_mock_missing_trail(self) -> None:
        """Verify handling of a missing trail."""
        self.repository.get.return_value = None

        result = self.catalog.get("missing-trail")

        self.assertIsNone(result)
        self.repository.get.assert_called_once_with(
            "missing-trail"
        )

    def test_patch_sorting_strategy(self) -> None:
        """Verify that the selected Strategy is invoked."""
        with patch.object(
            SORT_OPTIONS["shortest"],
            "sort",
            return_value=[self.easy],
        ) as mock_sort:
            result = self.catalog.find(
                difficulty="Easy",
                sort="shortest",
            )

            mock_sort.assert_called_once_with([self.easy])
            self.assertEqual(result, [self.easy])

    def test_patch_json_file(self) -> None:
        """Verify JSON loading without reading a real file."""
        path = Path("mock-trails.json")
        repository = JsonTrailRepository(path)

        raw_data = json.dumps([asdict(self.easy)])

        with patch.object(
            Path,
            "read_text",
            autospec=True,
            return_value=raw_data,
        ) as mock_read:
            result = repository.all()

            mock_read.assert_called_once_with(
                path,
                encoding="utf-8",
            )

            self.assertEqual(result, [self.easy])

    def test_patch_invalid_json(self) -> None:
        """Verify handling of malformed JSON input."""
        repository = JsonTrailRepository(
            Path("mock-trails.json")
        )

        with patch.object(
            Path,
            "read_text",
            return_value="invalid JSON",
        ):
            with self.assertRaises(json.JSONDecodeError):
                repository.all()


if __name__ == "__main__":
    unittest.main()
