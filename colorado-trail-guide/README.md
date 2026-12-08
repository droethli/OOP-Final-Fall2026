# Colorado Trail Guide — Application Documentation

A Python and Flask hiking catalog demonstrating object-oriented design. See the [root README](../README.md) for team information, detailed run and test instructions, project evidence, and final deliverables.

## Features

- 26 sourced complete hiking routes and 30,340 named, hiking-permitted COTREX GIS segments in the bundled data.
- Search by name, region, park, or land manager.
- Filters for listing type, difficulty (including unrated records), and route shape.
- Seven sorting strategies: featured, shortest, longest, least ascent, most ascent, alphabetical, and difficulty.
- Paginated results (25 per page), individual listing details, and source links where available.
- Unknown distance and elevation measurements sort last.

Complete routes and individual GIS segments are not interchangeable. Missing data remains unknown. No live trail conditions, maps, navigation, accounts, or review submission are implemented. `User` and `Review` are extension models only.

## Run locally

From this directory, on Linux, WSL, macOS, or Codespaces:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make run
```

Open <http://127.0.0.1:8000>. Forward port 8000 in Codespaces. Stop with Ctrl+C. On native Windows, activate `.venv\Scripts\Activate.ps1` and run `python -m trailguide`.

## Run with Docker

```bash
docker build -t colorado-trail-guide:production .
docker run --rm -p 8000:8000 colorado-trail-guide:production
```

Open <http://localhost:8000>. For the official course image and GitHub Actions configuration, see [CI-CD.md](CI-CD.md).

## Run tests and quality checks

With the virtual environment active:

```bash
make install
make test
make pytest
make coverage
make check
```

See [TESTING.md](TESTING.md) and [QUALITY.md](QUALITY.md). The coverage configuration enforces 100% statement coverage. After building the production image, use `bash scripts/docker-smoke-test.sh` to check server startup, health, homepage, and search.

## Application structure

| File | Responsibility |
| --- | --- |
| `trailguide/__init__.py` | Flask application factory, dependency injection, HTTP routes and pagination |
| `trailguide/__main__.py` | Local development server entry point |
| `trailguide/models.py` | Immutable domain models and display properties |
| `trailguide/factory.py` | Trail construction and validation |
| `trailguide/repository.py` | Repository abstraction and sample JSON storage |
| `trailguide/cotrex_repository.py` | GIS segment adapter and repository |
| `trailguide/featured_routes_repository.py` | Complete hiking-route adapter and repository |
| `trailguide/combined_repository.py` | Composite repository with duplicate-slug detection |
| `trailguide/service.py` | TrailCatalog filtering, lookup, summary, and sorting strategies |
| `trailguide/templates/` | HTML templates |
| `trailguide/static/` | CSS styling |
| `trailguide/data/` | Bundled JSON data and import summary |
| `tests/` | Unit, integration, property-based and mocking tests |
| `import_cotrex_trails.py` | Offline COTREX segment import |

The [4+1 architectural views](../4+1/README.md) explain the design patterns and relationships in detail.

## Data sources and loading

`create_app()` checks for `featured_hiking_routes.json` and `cotrex_hiking_segments.json`. It combines available sources using `CombinedTrailRepository`, with featured routes first. If neither file exists, it falls back to `JsonTrailRepository` and four illustrative sample records in `trails.json`. Source repositories load and index data lazily. Normal web requests do not call the COTREX API.

The segment import includes named segments explicitly marked as hiking-permitted. Segment distances are not complete hiking-route distances. See [ROUTES_DATA_GUIDE.md](ROUTES_DATA_GUIDE.md) for attribution, data limitations, and route maintenance instructions.

### Refreshing the COTREX segment data

The bundled dataset already allows the application to run without importing new records. For a limited trial import, use a separate output directory so that the committed catalog is not overwritten:

```bash
python3 import_cotrex_trails.py --limit 100 --output-dir /tmp/cotrex-sample
```

To refresh the actual segment dataset, run the importer without `--limit`:

```bash
python3 import_cotrex_trails.py --output-dir trailguide/data
make check
```

The import requires network access. Review the generated files before committing them and rebuild the production image to bundle updated data.

## Deployment

The production Docker image runs Gunicorn on `0.0.0.0:8000`. The `/health` endpoint returns a JSON status response. Deployment to EC2 is separate from the GitHub Actions quality and Docker checks. Verify the final deployed endpoint independently. Keep deployment keys and credentials outside the repository.
