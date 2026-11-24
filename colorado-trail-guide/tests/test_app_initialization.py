
"""Tests for automatic application repository selection."""

import unittest
from unittest.mock import patch

from flask import Flask

from trailguide import create_app


class AppInitializationTests(unittest.TestCase):
    """Verify automatic repository configuration."""

    def test_combined_repository_initialization(self) -> None:
        """Use both repositories when datasets are available."""
        with (
            patch(
                "trailguide.DEFAULT_FEATURED_ROUTES_PATH"
            ) as featured_path,
            patch(
                "trailguide.DEFAULT_COTREX_PATH"
            ) as cotrex_path,
            patch(
                "trailguide.FeaturedHikingRouteRepository",
                autospec=True,
            ) as featured,
            patch(
                "trailguide.CotrexTrailRepository",
                autospec=True,
            ) as cotrex,
            patch(
                "trailguide.CombinedTrailRepository",
                autospec=True,
            ) as combined,
            patch(
                "trailguide.TrailCatalog",
                autospec=True,
            ) as catalog,
        ):
            featured_path.is_file.return_value = True
            cotrex_path.is_file.return_value = True

            app = create_app()

            self.assertIsInstance(app, Flask)

            featured.assert_called_once_with()
            cotrex.assert_called_once_with()

            combined.assert_called_once_with([
                featured.return_value,
                cotrex.return_value,
            ])

            catalog.assert_called_once_with(
                combined.return_value
            )

            response = app.test_client().get("/health")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json, {"status": "ok"})

    def test_fallback_repository_initialization(self) -> None:
        """Use the starter dataset when both files are absent."""
        with (
            patch(
                "trailguide.DEFAULT_FEATURED_ROUTES_PATH"
            ) as featured_path,
            patch(
                "trailguide.DEFAULT_COTREX_PATH"
            ) as cotrex_path,
            patch(
                "trailguide.JsonTrailRepository",
                autospec=True,
            ) as fallback,
            patch(
                "trailguide.CombinedTrailRepository",
                autospec=True,
            ) as combined,
            patch(
                "trailguide.TrailCatalog",
                autospec=True,
            ) as catalog,
        ):
            featured_path.is_file.return_value = False
            cotrex_path.is_file.return_value = False

            app = create_app()

            self.assertIsInstance(app, Flask)

            fallback.assert_called_once_with()
            combined.assert_not_called()

            catalog.assert_called_once_with(
                fallback.return_value
            )

            response = app.test_client().get("/health")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json, {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
