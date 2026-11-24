"""Unit tests for TrailCatalog and sorting strategies."""

import unittest

from trailguide.models import Trail
from trailguide.repository import TrailRepository
from trailguide.service import (
    FeaturedSort,
    LeastClimbSort,
    ShortestSort,
    TrailCatalog,
)


class MemoryRepository(TrailRepository):
    """In-memory repository used only for testing."""

    def __init__(self):
        self.trails = [
            Trail(
                "long-trail",
                "Long Trail",
                "Boulder",
                "Test Park",
                8.0,
                1200,
                "Hard",
                "Loop",
                "Long trail for testing",
                ("Views",),
                "mountain",
            ),
            Trail(
                "short-trail",
                "Short Trail",
                "Grand Junction",
                "Test Park",
                2.0,
                200,
                "Easy",
                "Loop",
                "Short trail for testing",
                ("Desert",),
                "desert",
            ),
            Trail(
                "medium-trail",
                "Medium Trail",
                "Denver",
                "Another Park",
                5.0,
                600,
                "Moderate",
                "Out and back",
                "Medium trail for testing",
                ("Lake",),
                "alpine",
            ),
        ]

    def all(self) -> list[Trail]:
        return self.trails


class TrailCatalogTests(unittest.TestCase):
    """Tests for the TrailCatalog service."""

    def setUp(self):
        self.repository = MemoryRepository()
        self.catalog = TrailCatalog(self.repository)

    def test_find_all_trails(self):
        trails = self.catalog.find()

        self.assertEqual(len(trails), 3)

    def test_filter_by_difficulty(self):
        trails = self.catalog.find(difficulty="Easy")

        self.assertEqual(len(trails), 1)
        self.assertEqual(trails[0].name, "Short Trail")

    def test_search_by_region(self):
        trails = self.catalog.find(query="grand junction")

        self.assertEqual(len(trails), 1)
        self.assertEqual(trails[0].name, "Short Trail")

    def test_get_existing_trail(self):
        trail = self.catalog.get("medium-trail")

        self.assertIsNotNone(trail)
        assert trail is not None
        self.assertEqual(trail.name, "Medium Trail")

    def test_get_missing_trail(self):
        trail = self.catalog.get("does-not-exist")

        self.assertIsNone(trail)


class SortStrategyTests(unittest.TestCase):
    """Tests for the trail sorting Strategy classes."""

    def setUp(self):
        self.trails = MemoryRepository().all()

    def test_shortest_sort(self):
        result = ShortestSort().sort(self.trails)

        self.assertEqual(
            [trail.slug for trail in result],
            ["short-trail", "medium-trail", "long-trail"],
        )

    def test_least_climb_sort(self):
        result = LeastClimbSort().sort(self.trails)

        self.assertEqual(
            [trail.slug for trail in result],
            ["short-trail", "medium-trail", "long-trail"],
        )

    def test_featured_sort_keeps_original_order(self):
        result = FeaturedSort().sort(self.trails)

        self.assertEqual(
            [trail.slug for trail in result],
            ["long-trail", "short-trail", "medium-trail"],
        )
