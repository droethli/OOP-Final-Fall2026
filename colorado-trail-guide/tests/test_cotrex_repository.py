"""Tests for the COTREX adapter and repository without network calls."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any
import unittest

from trailguide.cotrex_repository import (
    CotrexTrailAdapter, CotrexTrailRepository,
)
from trailguide.service import TrailCatalog


SAMPLE_RECORD: dict[str, Any] = {
    "slug": "test-trail-123",
    "name": "Test Trail",
    "region": None,
    "park": None,
    "distance_miles": 1.4,
    "elevation_gain_feet": None,
    "difficulty": None,
    "route_type": None,
    "description": None,
    "highlights": [],
    "theme": None,
    "source": "Colorado Parks and Wildlife / COTREX",
    "source_url": None,
    "data_type": "trail_segment_not_complete_hiking_route",
    "hiking_allowed": "yes",
    "manager": "Bureau of Land Management",
}


class CotrexRepositoryTests(unittest.TestCase):
    def test_adapter_preserves_unknown_data(self):
        trail = CotrexTrailAdapter.adapt(SAMPLE_RECORD)
        self.assertEqual(trail.distance_label, "1.4 mi")
        self.assertEqual(trail.elevation_label, "Not available")
        self.assertEqual(trail.difficulty_label, "Not rated")
        self.assertTrue(trail.is_segment)

    def test_adapter_rejects_non_hiking_segment(self):
        with self.assertRaises(ValueError):
            CotrexTrailAdapter.adapt({**SAMPLE_RECORD, "hiking_allowed": "no"})

    def test_repository_search_and_detail(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "cotrex_hiking_segments.json"
            path.write_text(json.dumps([
                SAMPLE_RECORD,
                {
                    **SAMPLE_RECORD, "slug": "non-hiking",
                    "hiking_allowed": "no",
                },
                {**SAMPLE_RECORD, "slug": "other-456", "name": "Other Trail",
                 "distance_miles": None, "manager": "US Forest Service"},
            ]), encoding="utf-8")
            repository = CotrexTrailRepository(path)
            catalog = TrailCatalog(repository)
            self.assertEqual(len(repository.all()), 2)
            self.assertEqual([t.slug for t in catalog.find(sort="shortest")],
                             ["test-trail-123", "other-456"])
            self.assertEqual(len(catalog.find(query="forest")), 1)
            self.assertEqual(len(catalog.find(difficulty="Unknown")), 2)
            self.assertIsNotNone(repository.get("test-trail-123"))
            self.assertIsNone(repository.get("non-hiking"))


if __name__ == "__main__":
    unittest.main()
