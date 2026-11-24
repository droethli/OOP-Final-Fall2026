
"""Unit tests for the application entry point."""

import os
import runpy
import unittest
from unittest.mock import patch


class ApplicationEntryPointTests(unittest.TestCase):
    """Verify application startup and port configuration."""

    def test_default_port(self) -> None:
        """Start the application using the default port."""
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("trailguide.create_app") as create_app,
        ):
            runpy.run_module(
                "trailguide.__main__",
                run_name="__main__",
            )

            create_app.assert_called_once_with()

            create_app.return_value.run.assert_called_once_with(
                host="127.0.0.1",
                port=8000,
            )

    def test_custom_port(self) -> None:
        """Start the application using a configured port."""
        with (
            patch.dict(os.environ, {"PORT": "9000"}),
            patch("trailguide.create_app") as create_app,
        ):
            runpy.run_module(
                "trailguide.__main__",
                run_name="__main__",
            )

            create_app.assert_called_once_with()

            create_app.return_value.run.assert_called_once_with(
                host="127.0.0.1",
                port=9000,
            )

    def test_import_does_not_start_server(self) -> None:
        """Ensure the import guard prevents server startup."""
        with patch("trailguide.create_app") as create_app:
            runpy.run_module(
                "trailguide.__main__",
                run_name="trailguide.__main__",
            )

            create_app.assert_not_called()


if __name__ == "__main__":
    unittest.main()
