# Colorado Trail Guide — API and Code Reference

This reference describes the public Python interfaces in `trailguide/` and the HTTP routes exposed by the Flask application. It documents the implemented behavior, not proposed features. See the [4+1 architectural views](../4+1/README.md), [testing documentation](TESTING.md), and [data guide](ROUTES_DATA_GUIDE.md) for related information.

## Application entry points

Source: [`trailguide/__init__.py`](trailguide/__init__.py) and [`trailguide/__main__.py`](trailguide/__main__.py).

### `create_app(repository: TrailRepository | None = None) -> Flask`

Creates and configures the Flask application, registers the three application routes, and constructs a `TrailCatalog`.

- `repository`: optional injected data source. Tests can supply an implementation of `TrailRepository` instead of reading production files.
- Returns a configured `Flask` application.
- When `repository` is `None`, the application combines available featured-route and GIS-segment repositories, in that order. If neither source file exists, it uses `JsonTrailRepository`.
- Construction checks file existence but does not load the catalog or download remote data.

`PAGE_SIZE = 25` controls listing pagination. Running `python -m trailguide` starts Flask locally at `127.0.0.1` on the port specified by `PORT` (default `8000`). The production Docker image uses Gunicorn with `trailguide:create_app()`.

## Domain models

Source: [`trailguide/models.py`](trailguide/models.py).

### `Trail`

An immutable (`@dataclass(frozen=True)`) representation of a trail listing. Prefer `TrailFactory.create()` when constructing a trail from external data; directly constructing the dataclass does not apply the factory's validation.

| Constructor field | Type | Description |
| --- | --- | --- |
| `slug` | `str` | Identifier used in detail URLs and repository lookups. |
| `name` | `str` | Display name. |
| `region` | `str \| None` | Geographic region, if available. |
| `park` | `str \| None` | Park or recreation area, if available. |
| `distance_miles` | `float \| None` | Route distance or individual segment length in miles. |
| `elevation_gain_feet` | `int \| None` | Elevation gain in feet, if available. |
| `difficulty` | `str \| None` | Easy, Moderate, Hard, or unknown (`None`). |
| `route_type` | `str \| None` | Route shape, if available. |
| `description` | `str \| None` | Descriptive text. |
| `highlights` | `tuple[str, ...]` | Immutable sequence of trail highlights. |
| `theme` | `str \| None` | Trail theme, if available. |
| `source` | `str \| None` | Source attribution; defaults to `None`. |
| `source_url` | `str \| None` | Original listing URL; defaults to `None`. |
| `data_type` | `str \| None` | Listing classification; defaults to `None`. |
| `manager` | `str \| None` | Land manager; defaults to `None`. |

The first eleven fields are required constructor arguments, even when their values may be `None`.

| Read-only property | Return type | Behavior |
| --- | --- | --- |
| `distance_label` | `str` | Formatted mileage (e.g., `2.5 mi`) or `Not available`. |
| `elevation_label` | `str` | Formatted feet (e.g., `1,200 ft`) or `Not available`. |
| `difficulty_label` | `str` | Difficulty or `Not rated`. |
| `is_segment` | `bool` | True only for `data_type == "trail_segment_not_complete_hiking_route"`. |
| `is_route` | `bool` | True only for `data_type == "complete_hiking_route"`. |

### Future extension models

| Class / constructor | Purpose |
| --- | --- |
| `User(id: str, display_name: str)` | Immutable placeholder for future accounts. |
| `Review(trail_slug: str, author_id: str, rating: int, text: str)` | Immutable placeholder for future trail reviews. |

Neither model is used by the running application; there are no account or review endpoints.

## Factory

Source: [`trailguide/factory.py`](trailguide/factory.py).

### `TrailFactory.create(data: dict[str, Any]) -> Trail` (static method)

Constructs a `Trail` from a dictionary. The required keys are the first eleven `Trail` fields above (`TrailFactory.REQUIRED_FIELDS`). `source`, `source_url`, `data_type`, and `manager` are optional. Highlights are converted to a tuple; an empty or missing-value collection becomes an empty tuple (the key itself is required).

Raises `ValueError` for missing required keys, blank or non-string slugs/names, unsupported non-null difficulty, negative distance, or negative elevation gain. `None` measurements are allowed. `VALID_DIFFICULTIES` contains `Easy`, `Moderate`, and `Hard`. The factory does not validate every field's Python type; callers should supply correctly typed data.

## Adapters

| Source / class | Public method | Contract |
| --- | --- | --- |
| [`cotrex_repository.py`](trailguide/cotrex_repository.py) — `CotrexTrailAdapter` | `adapt(record: dict[str, Any]) -> Trail` (static) | Accepts records explicitly marked `hiking_allowed == "yes"`; requires `slug` and `name`, preserves available metadata, defaults source attribution, and labels the result as a GIS segment. Rejects non-permitted records with `ValueError`; absent `slug` or `name` raises `KeyError`. |
| [`featured_routes_repository.py`](trailguide/featured_routes_repository.py) — `FeaturedHikingRouteAdapter` | `adapt(record: dict[str, Any]) -> Trail` (static) | Requires explicit hiking permission, a string URL beginning with `https://trails.colorado.gov/routes/`, and `data_type == "complete_hiking_route"`. Raises `ValueError` when these requirements are unmet. |

Both adapters delegate final object construction and validation to `TrailFactory.create()` and can propagate its errors.

## Repository interfaces and implementations

### `TrailRepository` (abstract class)

Source: [`trailguide/repository.py`](trailguide/repository.py).

| Method | Parameters | Return / behavior |
| --- | --- | --- |
| `all() -> list[Trail]` (abstract) | None | All available listings. Subclasses must implement this method. |
| `get(slug: str) -> Trail \| None` | `slug`: listing identifier | First matching listing, or `None`. The base implementation searches `all()` linearly. |

### Concrete repositories

| Class / source | Constructor | Public methods and behavior |
| --- | --- | --- |
| `JsonTrailRepository` ([source](trailguide/repository.py)) | `JsonTrailRepository(path: Path \| None = None)` | `all() -> list[Trail]` rereads the supplied JSON file or bundled `data/trails.json` and applies the factory. Inherits linear `get(slug)`. |
| `FeaturedHikingRouteRepository` ([source](trailguide/featured_routes_repository.py)) | `FeaturedHikingRouteRepository(path: Path \| None = None)` | `all() -> list[Trail]` lazily reads `data/featured_hiking_routes.json` by default. `get(slug: str) -> Trail \| None` uses a cached slug index. Rejects non-list data and duplicate route slugs with `ValueError`. |
| `CotrexTrailRepository` ([source](trailguide/cotrex_repository.py)) | `CotrexTrailRepository(path: Path \| None = None)` | `all() -> list[Trail]` lazily reads `data/cotrex_hiking_segments.json` by default, skipping records not explicitly hiking-permitted. `get(slug: str) -> Trail \| None` uses a cached slug index. Rejects non-list data. This repository alone does not reject duplicate slugs. |
| `CombinedTrailRepository` ([source](trailguide/combined_repository.py)) | `CombinedTrailRepository(repositories: Iterable[TrailRepository])` | `all() -> list[Trail]` combines child data in supplied order and raises `ValueError` on duplicate slugs. `get(slug: str) -> Trail \| None` uses the merged slug index. The iterable is stored as a tuple. |

The featured, COTREX and combined implementations load data on first access and return fresh list containers from `all()`. They retain immutable `Trail` objects in process memory. Their `_load()` methods are internal, not public API. File and JSON parsing errors propagate to callers; there is no network fallback. A new process or repository instance is required to reload cached data.

## Sorting strategies

Source: [`trailguide/service.py`](trailguide/service.py).

`SortStrategy` is an abstract class defining `sort(trails: list[Trail]) -> list[Trail]`. All seven implementations return a new list without changing the caller's list. `SORT_OPTIONS` maps string keys to strategy instances.

| Key | Concrete class | Ordering |
| --- | --- | --- |
| `featured` | `FeaturedSort` | Retains repository order. |
| `shortest` | `ShortestSort` | Distance ascending; unknown distances last. |
| `longest` | `LongestSort` | Distance descending; unknown distances last. |
| `least-climb` | `LeastClimbSort` | Elevation gain ascending; unknown gains last. |
| `most-climb` | `MostClimbSort` | Elevation gain descending; unknown gains last. |
| `name` | `AlphabeticalSort` | Case-insensitive name order. |
| `difficulty` | `DifficultySort` | Easy, Moderate, Hard, then other/unknown ratings; ties ordered by case-insensitive name. |

## Catalog service

Source: [`trailguide/service.py`](trailguide/service.py).

### `TrailCatalog(repository: TrailRepository)`

Accepts the repository through dependency injection and stores it as `repository`.

### `find(query: str = "", difficulty: str = "all", sort: str = "featured", kind: str = "all", route_type: str = "all") -> list[Trail]`

Searches, filters and orders all matching listings. The Python service does not paginate results; pagination occurs in the Flask route.

| Parameter | Accepted values / behavior |
| --- | --- |
| `query` | Case-insensitive substring search over name, region, park and manager; whitespace is trimmed. Empty text matches all. |
| `difficulty` | `all`, `Easy`, `Moderate`, `Hard`, `Unknown` (matches `None`); other values are compared literally. |
| `sort` | A key from `SORT_OPTIONS`; unknown keys fall back to `featured`. |
| `kind` | `all`, `route` (non-segments, including fallback examples), or `segment`. The implementation treats other non-`all`, non-`segment` values as non-segment selection. |
| `route_type` | `all` or an exact route shape string (such as `Loop` or `Out & Back`). |

Returns the sorted list of matches, which may be empty. Filters are combined using AND.

### `summary() -> dict[str, object]`

Returns catalog-wide counts and filter options, not counts for the current search:

- `routes` (`int`): number of listings whose `is_route` property is true.
- `segments` (`int`): number of listings whose `is_segment` property is true.
- `route_types` (`list[str]`): sorted unique nonempty route shapes from complete hiking routes.

### `get(slug: str) -> Trail | None`

Returns the repository's matching listing or `None` if the slug does not exist.

## HTTP endpoints

The application serves HTML pages with Flask/Jinja, plus a JSON health endpoint. It does not implement a separate JSON trail REST API. All documented application endpoints are read-only.

| Method and route | Parameters | Success response | Other behavior |
| --- | --- | --- | --- |
| `GET /` | Query parameters listed below | `200 OK`, HTML catalog page | Empty results display a message; page is clamped to a valid range. |
| `GET /trails/<slug>` | `slug`: path parameter identifying a listing | `200 OK`, HTML detail page | `404 Not Found` for unknown slug. Links to an original source when its URL begins with `https://`. |
| `GET /health` | None | `200 OK`, JSON `{"status": "ok"}` | Does not access the catalog; confirms the web process responds, not dataset validity. |

### `GET /` query parameters

| Name | Default | Description |
| --- | --- | --- |
| `q` | Empty string | Trimmed and limited to 100 characters before calling `find()`. |
| `difficulty` | `all` | Difficulty filter; `Unknown` is displayed as Unrated. |
| `sort` | `featured` | Sorting strategy key. |
| `kind` | `all` | Listing type (`all`, `route`, `segment`). |
| `route_type` | `all` | Exact route shape. |
| `page` | `1` | Integer page number; invalid input defaults to 1, and values are clamped to the available range. Each page contains at most 25 listings. |

Example requests with the local server running:

```bash
curl -i 'http://127.0.0.1:8000/health'
curl 'http://127.0.0.1:8000/?q=lake&kind=route&difficulty=Easy&sort=shortest&page=1'
curl -i 'http://127.0.0.1:8000/trails/nonexistent-slug'
```

The first request returns a JSON health response, the second returns HTML, and the third should return 404 for a nonexistent listing.

## Python usage example

From `colorado-trail-guide/` with dependencies installed:

```python
from trailguide.combined_repository import CombinedTrailRepository
from trailguide.cotrex_repository import CotrexTrailRepository
from trailguide.featured_routes_repository import FeaturedHikingRouteRepository
from trailguide.service import TrailCatalog

repository = CombinedTrailRepository([
    FeaturedHikingRouteRepository(),
    CotrexTrailRepository(),
])
catalog = TrailCatalog(repository)
matches = catalog.find(query="lake", kind="route", sort="shortest")
for trail in matches[:5]:
    print(trail.name, trail.distance_label)
```

This uses both committed datasets; no live COTREX request is made. For testing, inject a small `TrailRepository` implementation instead of loading the full datasets.

## Offline data maintenance

Source: [`import_cotrex_trails.py`](import_cotrex_trails.py). This script is not imported by the Flask application. Run it separately to refresh the GIS dataset. A limited download should use a temporary output directory rather than replacing the full production data.

```bash
python3 import_cotrex_trails.py --limit 20 --output-dir /tmp/trailguide-sample
```

| Function (untyped in source) | Behavior |
| --- | --- |
| `api_query(**params)` | Sends a POST to the ArcGIS query endpoint and returns decoded JSON; retries transport/JSON errors, raises `RuntimeError` after repeated failures, or `ValueError` for an ArcGIS error response. |
| `hiking_status(value)` | Normalizes a raw status into `yes`, `no`, or `unknown`. |
| `slugify(name, object_id)` | Returns a lowercase identifier with the object ID appended. |
| `make_segment(attributes)` | Converts named GIS feature attributes into a segment dictionary, or returns `None` for unnamed features. |
| `write_json(path, value)` | Writes formatted JSON to a temporary file, then replaces the output file; returns `None`. |
| `main()` | Parses `--output-dir` and `--limit`, downloads records in batches and writes the three JSON outputs documented in the data guide. |

## Design and testing references

- [Logical view](../4+1/Logical%20View.png): class relationships, interfaces and patterns.
- [Developmental view](../4+1/Developmental%20View.png): module and build dependencies.
- [Process view](../4+1/Process%20View.png): request and cache lifecycle.
- [Physical view](../4+1/Physical%20View.png): deployment environment.
- [Scenario view](../4+1/Scenario%20View.png): supported interactions.
- [Automated testing](TESTING.md): unit, property-based and mocking tests.
- [Code quality](QUALITY.md): coverage, static checks and security checks.
