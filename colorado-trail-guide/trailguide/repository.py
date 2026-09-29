"""Data access lives here so the UI need not know its storage format."""

from abc import ABC, abstractmethod
from importlib.resources import files
import json

from .models import Trail


class TrailRepository(ABC):
    @abstractmethod
    def all(self) -> list[Trail]:
        """Return available trails."""

    def get(self, slug: str) -> Trail | None:
        return next((trail for trail in self.all() if trail.slug == slug), None)


class JsonTrailRepository(TrailRepository):
    """Read the starter dataset; replace this class for a database later."""

    def __init__(self, path=None):
        self.path = path

    def all(self) -> list[Trail]:
        if self.path is None:
            source = files("trailguide").joinpath("data/trails.json")
            raw = source.read_text(encoding="utf-8")
        else:
            raw = self.path.read_text(encoding="utf-8")
        return [Trail(**{**item, "highlights": tuple(item["highlights"])})
                for item in json.loads(raw)]
