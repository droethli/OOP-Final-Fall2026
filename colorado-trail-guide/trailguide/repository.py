"""Data access lives here so the UI need not know its storage format."""

from abc import ABC, abstractmethod
from importlib.resources import files
import json
from pathlib import Path

from .factory import TrailFactory
from .models import Trail


class TrailRepository(ABC):
    """Interface for any trail data source."""

    @abstractmethod
    def all(self) -> list[Trail]:
        """Return available trails."""

    def get(self, slug: str) -> Trail | None:
        return next(
            (trail for trail in self.all() if trail.slug == slug), None
        )


class JsonTrailRepository(TrailRepository):
    """Read illustrative starter trails from JSON."""

    def __init__(self, path: Path | None = None):
        self.path = path

    def all(self) -> list[Trail]:
        if self.path is None:
            raw = files("trailguide").joinpath("data/trails.json").read_text(
                encoding="utf-8"
            )
        else:
            raw = self.path.read_text(encoding="utf-8")
        return [TrailFactory.create(item) for item in json.loads(raw)]
