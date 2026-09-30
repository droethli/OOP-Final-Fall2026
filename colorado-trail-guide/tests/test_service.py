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