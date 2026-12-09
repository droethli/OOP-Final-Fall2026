# Colorado Trail Guide

A Python and Flask web application for discovering Colorado hiking routes and trail segments while demonstrating object-oriented programming, software design patterns, automated testing, and containerized deployment.

See the [root README](../README.md) for team information, project evidence, architectural documentation, and final deliverables.

## Features

- 26 sourced complete hiking routes.
- 30,340 named hiking-permitted COTREX GIS trail segments.
- Search by trail name, region, park, or land manager.
- Filter by difficulty, listing type, and route shape.
- Seven interchangeable sorting strategies.
- Paginated results with 25 listings per page.
- Individual trail details and available source links.
- AWS deployment using a Docker production container.
- Automated testing and CI/CD quality checks.
- Sorting strategies: featured, shortest, longest, least ascent, most ascent, alphabetical, and difficulty.
- Unknown distance and elevation measurements sort last.

Complete hiking routes and individual GIS segments are kept distinct. Missing measurements are displayed as unavailable rather than estimated.

## Run Locally

From the repository root, using WSL, Linux, macOS, or GitHub Codespaces:

```bash
cd colorado-trail-guide
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make run
```

Open <http://127.0.0.1:8000> in a browser.

In GitHub Codespaces, forward port 8000 using the Ports tab.

Stop the server with Ctrl+C.

On native Windows, activate the virtual environment using `.venv\Scripts\Activate.ps1` in PowerShell and run `python -m trailguide`.

## Run with Docker

From the `colorado-trail-guide/` directory:

```bash
docker build -t colorado-trail-guide:production .
docker run --rm -p 8000:8000 colorado-trail-guide:production
```

Open <http://localhost:8000>.

The production container uses Gunicorn as its web server.

The health endpoint is available at:

<http://localhost:8000/health>

For additional information about Docker, the official course container, and GitHub Actions, see [CI-CD.md](CI-CD.md).

## Testing and Code Quality

Activate the virtual environment and run:

```bash
make install
make test
make pytest
make coverage
make check
```

| Command | Purpose |
| --- | --- |
| `make install` | Installs development dependencies |
| `make test` | Runs unittest discovery |
| `make pytest` | Runs the Pytest suite |
| `make coverage` | Runs tests with statement coverage enforcement |
| `make coverage-html` | Generates an HTML coverage report |
| `make typecheck` | Runs Mypy static type checking |
| `make lint` | Runs Flake8 |
| `make security` | Runs Bandit security analysis |
| `make compile` | Verifies Python compilation |
| `make check` | Runs the complete quality-check pipeline |

The recorded test evidence demonstrates 53 passing tests and 100% statement coverage.

The application uses unit testing, Hypothesis property-based testing, mocking, and Flask application testing.

After building the production Docker image, run:

```bash
bash scripts/docker-smoke-test.sh
```

Additional documentation:

- [Testing Documentation](TESTING.md)
- [Code Quality Documentation](QUALITY.md)
- [Coverage Evidence](../screenshots/coverage-100.png)
- [Passing Test Evidence](../screenshots/unit-tests-53.png)

## Object-Oriented Design

The application separates domain models, repositories, service logic, and the Flask web interface.

It demonstrates encapsulation, abstraction, inheritance, polymorphism, and dependency injection.

### Implemented Design Patterns

| Pattern | Implementation | Purpose |
| --- | --- | --- |
| Factory | `TrailFactory` | Centralizes trail construction and validation |
| Strategy | `SortStrategy` and seven concrete sorting classes | Provides interchangeable sorting behavior |
| Adapter | `CotrexTrailAdapter` and `FeaturedHikingRouteAdapter` | Converts different source formats into Trail objects |
| Composite | `CombinedTrailRepository` | Combines multiple repositories behind one interface |
| Repository | `TrailRepository` and its implementations | Separates data access from application logic |

The immutable `Trail` model encapsulates trail information and provides display properties.

The `TrailCatalog` service provides searching, filtering, sorting, lookup, and catalog summaries.

The `User` and `Review` models are extension points for potential future features. They are not currently exposed through the web application.

## Application Structure

| File or Directory | Responsibility |
| --- | --- |
| `trailguide/__init__.py` | Flask application factory, dependency injection, HTTP routes, and pagination |
| `trailguide/__main__.py` | Local development server entry point |
| `trailguide/models.py` | Domain models and display properties |
| `trailguide/factory.py` | Trail construction and validation |
| `trailguide/repository.py` | Abstract repository interface and sample JSON repository |
| `trailguide/cotrex_repository.py` | COTREX segment repository and adapter |
| `trailguide/featured_routes_repository.py` | Complete hiking-route repository and adapter |
| `trailguide/combined_repository.py` | Composite repository and duplicate-slug detection |
| `trailguide/service.py` | Searching, filtering, sorting, lookup, and catalog summaries |
| `trailguide/templates/` | HTML page templates |
| `trailguide/static/` | CSS styling and static assets |
| `trailguide/data/` | JSON datasets and import summary |
| `tests/` | Automated, property-based, and mocking tests |
| `import_cotrex_trails.py` | Offline COTREX data importer |
| `Makefile` | Development and quality-check commands |
| `Dockerfile` | Production container configuration |
| `Dockerfile.course` | Official course-based development container |

## Architecture and API Documentation

The application follows the 4+1 architectural view model.

The five architectural views document the application's logical structure, development organization, runtime behavior, deployment environment, and user scenarios.

- [4+1 Architectural Documentation](../4+1/README.md)
- [Complete API Reference](API.md)

The API reference documents public classes, methods, properties, parameters, return values, exceptions, and HTTP endpoints.

### HTTP Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Trail catalog with search, filtering, sorting, and pagination |
| GET | `/trails/<slug>` | Individual trail details or HTTP 404 |
| GET | `/health` | Application health status |

The health endpoint returns:

```json
{"status": "ok"}
```

## Data Sources and Repository Loading

The application uses the following bundled datasets:

| Dataset | Description |
| --- | --- |
| `featured_hiking_routes.json` | 26 sourced complete hiking routes |
| `cotrex_hiking_segments.json` | 30,340 named hiking-permitted GIS segments |
| `cotrex_import_summary.json` | Metadata about the imported segment dataset |
| `trails.json` | Four illustrative fallback records |

During application initialization, `create_app()` checks for the complete hiking-route and COTREX segment datasets.

Available sources are combined using `CombinedTrailRepository`, with complete hiking routes appearing first.

If neither sourced dataset exists, the application falls back to `JsonTrailRepository` and the four illustrative sample records.

The sourced repositories load and index their data lazily and retain cached data in process memory.

Normal web requests do not require external COTREX API calls.

## Importing COTREX Trail Segments

The bundled dataset allows the application to run without downloading additional records.

To perform a limited trial import without overwriting the existing application dataset, run:

```bash
python3 import_cotrex_trails.py --limit 100 --output-dir /tmp/cotrex-sample
```

To refresh the actual COTREX segment dataset, run:

```bash
python3 import_cotrex_trails.py --output-dir trailguide/data
make check
```

The import process requires network access.

Only named segments explicitly marked as hiking-permitted are included.

Review generated files before committing them. Rebuild the production Docker image after updating bundled datasets.

COTREX GIS segments represent individual pieces of the trail network rather than verified end-to-end hiking routes.

Missing measurements, difficulty ratings, and route information remain unavailable rather than being fabricated.

See [ROUTES_DATA_GUIDE.md](ROUTES_DATA_GUIDE.md) for additional information about data sources, attribution, maintenance, and limitations.

## AWS Deployment

The Colorado Trail Guide application has been deployed on Amazon Web Services using an EC2 instance.

The production Docker container runs Gunicorn on `0.0.0.0:8000`.

The application includes a `/health` endpoint for deployment verification.

Documented AWS endpoint:

<http://ec2-184-169-235-8.us-west-1.compute.amazonaws.com/>

GitHub Actions automates quality checks and Docker image verification. AWS deployment is a separate process.

Deployment credentials, private keys, and other secrets must remain outside the repository.

## Application Screenshots

### Homepage

![Application Homepage](../screenshots/AWS%20Homepage.png)

### Trail Search

![Trail Search](../screenshots/AWS%20Search.png)

### Trail Filtering

![Trail Filtering](../screenshots/AWS%20Filtering.png)

### Trail Details

![Trail Details](../screenshots/AWS%20Details.png)

## Application Limitations

The current application does not provide:

- Live trail conditions or alerts.
- Interactive maps or navigation.
- User authentication.
- Account management.
- Review submission.
- Real-time COTREX API updates.

Users should verify official trail information, access rules, weather conditions, and safety information before hiking.

## Related Documentation

| Document | Description |
| --- | --- |
| [Root README](../README.md) | Project overview and final deliverables |
| [API Reference](API.md) | Public classes, methods, and HTTP endpoints |
| [4+1 Architecture](../4+1/README.md) | Architectural views and system design |
| [Testing](TESTING.md) | Automated testing, Hypothesis, and mocking |
| [Code Quality](QUALITY.md) | Coverage and static analysis |
| [CI/CD](CI-CD.md) | Docker and GitHub Actions |
| [Data Guide](ROUTES_DATA_GUIDE.md) | Dataset sources and maintenance |
| [Team Contributions](../CONTRIBUTIONS.md) | Individual development responsibilities |
