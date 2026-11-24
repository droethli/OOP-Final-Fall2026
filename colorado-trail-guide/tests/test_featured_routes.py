"""Offline tests for sourced hiking itineraries and combined trail listings."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from trailguide import create_app
from trailguide.combined_repository import CombinedTrailRepository
from trailguide.featured_routes_repository import (
    DEFAULT_FEATURED_ROUTES_PATH,
    FeaturedHikingRouteAdapter,
    FeaturedHikingRouteRepository,
)
from trailguide.models import Trail
from trailguide.repository import TrailRepository
from trailguide.service import TrailCatalog


class MemoryRepository(TrailRepository):
    def __init__(self, trails):
        self.trails = trails

    def all(self):
        return list(self.trails)


class FeaturedRoutesTests(unittest.TestCase):
    def setUp(self):
        self.routes = FeaturedHikingRouteRepository()
        self.route = self.routes.get('route-cotrex-5295')
        self.segment = Trail(
            slug='segment-test',
            name='Example GIS Segment',
            region='Grand Junction',
            park=None, distance_miles=.4, elevation_gain_feet=None,
            difficulty=None, route_type=None, description=None,
            highlights=(), theme=None,
            data_type='trail_segment_not_complete_hiking_route',
        )
        self.repo = CombinedTrailRepository(
            [self.routes, MemoryRepository([self.segment])]
        )
        self.catalog = TrailCatalog(self.repo)

    def test_sourced_routes_have_provenance_and_ratings(self):
        rows = json.loads(Path(DEFAULT_FEATURED_ROUTES_PATH).read_text())
        self.assertEqual(len(rows), 26)
        self.assertEqual(len(self.routes.all()), 26)
        self.assertEqual(len({t.slug for t in self.routes.all()}), 26)
        for t in self.routes.all():
            self.assertTrue(t.is_route)
            self.assertFalse(t.is_segment)
            self.assertIn(t.difficulty, ('Easy', 'Moderate', 'Hard'))
            self.assertIn(t.route_type, ('Loop', 'Out & Back'))
            self.assertTrue(
                (t.source_url or "").startswith(
                    "https://trails.colorado.gov/routes/"
                )
            )
            self.assertIsNotNone(t.distance_miles)
            self.assertIsNotNone(t.elevation_gain_feet)

    def test_adapter_rejects_unverified_record(self):
        record = json.loads(DEFAULT_FEATURED_ROUTES_PATH.read_text())[0]
        with self.assertRaises(ValueError):
            FeaturedHikingRouteAdapter.adapt(
                {**record, 'hiking_allowed': 'no'})
        with self.assertRaises(ValueError):
            FeaturedHikingRouteAdapter.adapt(
                {**record, 'source_url': 'https://other.test/x'}
            )

    def test_combined_default_prioritizes_full_routes(self):
        self.assertEqual(len(self.catalog.find()), 27)
        self.assertTrue(self.catalog.find()[0].is_route)
        self.assertEqual(self.repo.get('segment-test'), self.segment)
        self.assertEqual(
            self.repo.get('route-cotrex-5295'), self.route
        )

    def test_type_and_route_shape_filters(self):
        self.assertEqual(len(self.catalog.find(kind='segment')), 1)
        self.assertEqual(len(self.catalog.find(kind='route')), 26)
        loops = self.catalog.find(route_type='Loop')
        self.assertTrue(
            loops and all(t.is_route and t.route_type == 'Loop' for t in loops)
        )
        self.assertNotIn(self.segment, loops)
        self.assertEqual(self.catalog.find(
            kind='segment', route_type='Loop'), [])
        self.assertEqual(self.catalog.find(
            kind='route', difficulty='Unknown'), [])
        self.assertEqual(
            self.catalog.find(kind='segment', difficulty='Unknown'),
            [self.segment],
        )

    def test_search_routes_by_name_or_place(self):
        self.assertIn(self.route, self.catalog.find(query='palisade'))
        self.assertIn(self.segment, self.catalog.find(query='grand junction'))
        self.assertEqual(
            [t.slug for t in self.catalog.find(query='mount garfield')],
            ['route-cotrex-5295'],
        )

    def test_sorting_keeps_unknown_measurements_last(self):
        for sort in ('least-climb', 'most-climb', 'difficulty'):
            self.assertTrue(self.catalog.find(sort=sort)[-1].is_segment)
        longest = self.catalog.find(kind='route', sort='longest')
        longest_first = longest[0].distance_miles
        longest_last = longest[-1].distance_miles

        assert longest_first is not None
        assert longest_last is not None

        self.assertGreaterEqual(longest_first, longest_last)
        shortest = self.catalog.find(kind='route', sort='shortest')
        shortest_first = shortest[0].distance_miles
        shortest_last = shortest[-1].distance_miles

        assert shortest_first is not None
        assert shortest_last is not None

        self.assertLessEqual(shortest_first, shortest_last)

    def test_templates_filters_detail_and_source(self):
        app = create_app(self.repo).test_client()
        response = app.get(
            '/?kind=route&difficulty=Hard&route_type=Out+%26+Back'
            '&sort=most-climb'
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Mount Garfield', response.data)
        self.assertNotIn(b'Example GIS Segment', response.data)
        self.assertIn(b'Route shape', response.data)
        page_two = app.get('/?kind=route&page=2')
        self.assertIn(b'Page 2 of 2', page_two.data)
        detail = app.get('/trails/route-cotrex-5295')
        self.assertEqual(detail.status_code, 200)
        self.assertIn(b'2,134 ft', detail.data)
        self.assertIn(b'trails.colorado.gov/routes/5295', detail.data)
        segment = app.get('/trails/segment-test')
        self.assertIn(b'Not a complete hike', segment.data)

    def test_duplicate_slugs_are_rejected(self):
        repeated = CombinedTrailRepository([self.routes, self.routes])
        with self.assertRaises(ValueError):
            repeated.all()

    def test_repository_accepts_custom_file(self):
        row = json.loads(DEFAULT_FEATURED_ROUTES_PATH.read_text())[0]
        with TemporaryDirectory() as d:
            path = Path(d, 'routes.json')
            path.write_text(json.dumps([row]), encoding='utf-8')
            self.assertEqual(len(FeaturedHikingRouteRepository(path).all()), 1)


if __name__ == '__main__':
    unittest.main()
