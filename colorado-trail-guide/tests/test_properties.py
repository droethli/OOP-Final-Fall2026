
"""Property-based tests for trail sorting and filtering."""

import unittest

from hypothesis import given, settings
from hypothesis import strategies as st
from trailguide.service import SortStrategy

from trailguide.models import Trail
from trailguide.repository import TrailRepository
from trailguide.service import (
    SORT_OPTIONS,
    ShortestSort,
    LongestSort,
    LeastClimbSort,
    MostClimbSort,
    TrailCatalog,
)


@st.composite
def generated_trails(draw):
    """Generate trails with varying measurements and difficulties."""
    records = draw(
        st.lists(
            st.tuples(
                st.one_of(st.none(), st.integers(0, 100)),
                st.one_of(st.none(), st.integers(0, 15000)),
                st.sampled_from(
                    ["Easy", "Moderate", "Hard", None]
                ),
            ),
            min_size=0,
            max_size=50,
        )
    )

    return [
        Trail(
            slug=f"trail-{index}",
            name=f"Trail {index}",
            region="Colorado",
            park="Test Park",
            distance_miles=distance,
            elevation_gain_feet=elevation,
            difficulty=difficulty,
            route_type="Loop",
            description="Generated test trail",
            highlights=(),
            theme="mountain",
        )
        for index, (distance, elevation, difficulty)
        in enumerate(records)
    ]


class GeneratedRepository(TrailRepository):
    """In-memory repository containing generated trails."""

    def __init__(self, trails: list[Trail]) -> None:
        self._trails = trails

    def all(self) -> list[Trail]:
        """Return generated trails."""
        return list(self._trails)


class TrailPropertyTests(unittest.TestCase):
    """Verify properties across automatically generated data."""

    @settings(max_examples=100)
    @given(trails=generated_trails())
    def test_distance_sorting(self, trails: list[Trail]) -> None:
        """Verify ascending and descending distance sorting."""
        distances = [
            t.distance_miles for t in trails
            if t.distance_miles is not None
        ]

        shortest = ShortestSort().sort(trails)
        longest = LongestSort().sort(trails)

        self.assertEqual(
            [t.distance_miles for t in shortest
             if t.distance_miles is not None],
            sorted(distances),
        )

        self.assertEqual(
            [t.distance_miles for t in longest
             if t.distance_miles is not None],
            sorted(distances, reverse=True),
        )

    @settings(max_examples=100)
    @given(trails=generated_trails())
    def test_elevation_sorting(self, trails: list[Trail]) -> None:
        """Verify ascending and descending elevation sorting."""
        elevations = [
            t.elevation_gain_feet for t in trails
            if t.elevation_gain_feet is not None
        ]

        least = LeastClimbSort().sort(trails)
        most = MostClimbSort().sort(trails)

        self.assertEqual(
            [t.elevation_gain_feet for t in least
             if t.elevation_gain_feet is not None],
            sorted(elevations),
        )

        self.assertEqual(
            [t.elevation_gain_feet for t in most
             if t.elevation_gain_feet is not None],
            sorted(elevations, reverse=True),
        )

    @settings(max_examples=100)
    @given(trails=generated_trails())
    def test_unknown_measurements_last(
        self, trails: list[Trail]
    ) -> None:
        """Verify unknown measurements always appear last."""
        strategy: SortStrategy

        for strategy in (ShortestSort(), LongestSort()):
            result = strategy.sort(trails)
            flags = [
                t.distance_miles is None for t in result
            ]
            self.assertEqual(flags, sorted(flags))

        for strategy in (LeastClimbSort(), MostClimbSort()):
            result = strategy.sort(trails)
            flags = [
                t.elevation_gain_feet is None for t in result
            ]
            self.assertEqual(flags, sorted(flags))

    @settings(max_examples=100)
    @given(trails=generated_trails())
    def test_sort_preserves_trails(
        self, trails: list[Trail]
    ) -> None:
        """Verify all seven strategies preserve the input data."""
        original = list(trails)

        for strategy in SORT_OPTIONS.values():
            result = strategy.sort(trails)

            self.assertCountEqual(result, original)
            self.assertEqual(trails, original)

    @settings(max_examples=100)
    @given(
        trails=generated_trails(),
        difficulty=st.sampled_from(
            ["Easy", "Moderate", "Hard", "Unknown", "all"]
        ),
    )
    def test_difficulty_filter(
        self, trails: list[Trail], difficulty: str
    ) -> None:
        """Verify difficulty filtering returns matching trails."""
        catalog = TrailCatalog(GeneratedRepository(trails))

        result = catalog.find(difficulty=difficulty)

        if difficulty == "all":
            expected = trails
        elif difficulty == "Unknown":
            expected = [
                t for t in trails if t.difficulty is None
            ]
        else:
            expected = [
                t for t in trails
                if t.difficulty == difficulty
            ]

        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
