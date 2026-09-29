"""Checks for the main user journeys and swappable data source."""

import unittest

from trailguide import create_app
from trailguide.models import Trail
from trailguide.repository import TrailRepository
from trailguide.service import TrailCatalog


class MemoryRepository(TrailRepository):
    def all(self):
        return [
            Trail("long", "Long Ridge", "Boulder", "Sample Park", 8, 900,
                  "Hard", "Loop", "Test", ("Views",), "alpine"),
            Trail("short", "Short Walk", "Grand Junction", "Sample Park",
                  2, 100, "Easy", "Loop", "Test", ("Views",), "desert"),
        ]


class TrailAppTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(MemoryRepository()).test_client()

    def test_search_and_difficulty(self):
        response = self.app.get("/?q=grand+junction&difficulty=Easy")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Short Walk", response.data)
        self.assertNotIn(b"Long Ridge", response.data)

    def test_detail_and_missing_route(self):
        self.assertIn(b"100 ft", self.app.get("/trails/short").data)
        self.assertEqual(self.app.get("/trails/missing").status_code, 404)

    def test_sort_strategy(self):
        catalog = TrailCatalog(MemoryRepository())
        self.assertEqual([t.slug for t in catalog.find(sort="shortest")],
                         ["short", "long"])

    def test_health(self):
        self.assertEqual(self.app.get("/health").json, {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
