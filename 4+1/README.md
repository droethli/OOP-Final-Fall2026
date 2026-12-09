# Colorado Trail Guide: 4+1 Architectural Views

## Overview

The Colorado Trail Guide application follows the 4+1 architectural view model to describe its structure, behavior, implementation, deployment, and supported user scenarios.

These views describe the implementation in `colorado-trail-guide/trailguide/`. The PlantUML files are the editable sources, and the PNG files are their rendered copies.

## Architectural Views

| View | Source | Image | Focus |
| --- | --- | --- | --- |
| Logical | [logical.puml](logical.puml) | [Logical View.png](Logical%20View.png) | Domain classes, repositories, adapters, factory, and sorting strategies |
| Developmental | [developmental.puml](developmental.puml) | [Developmental View.png](Developmental%20View.png) | Modules, data files, tests, import CLI, Docker, and CI dependencies |
| Process | [process.puml](process.puml) | [Process View.png](Process%20View.png) | Startup, lazy loading, listing and detail requests, pagination, and health |
| Physical | [physical.puml](physical.puml) | [Physical View.png](Physical%20View.png) | Docker/Gunicorn runtime, per-worker caches, bundled JSON, and offline imports |
| Scenarios (+1) | [scenarios.puml](scenarios.puml) | [Scenario View.png](Scenario%20View.png) | Visitor interactions, health checks, and maintenance tasks |

## 1. Logical View

The logical view describes the object-oriented structure of the application, including domain models, class relationships, inheritance, interfaces, and implemented design patterns.

The application uses five design patterns:

- Factory
- Strategy
- Adapter
- Composite
- Repository

![Logical View](Logical%20View.png)

[View PlantUML source](logical.puml)

## 2. Developmental View

The developmental view describes how the source code is organized into modules and how the application components depend on one another.

It separates web modules, data access and domain models, offline maintenance, and quality/delivery tooling.

Arrows stay within each area. Its dependency tables retain the shared imports, repository wiring, test targets, and image dependencies that would otherwise connect those areas with many overlapping lines.

The import output repeats the segment file reference; it is the same file shown in the data-access area.

![Developmental View](Developmental%20View.png)

[View PlantUML source](developmental.puml)

## 3. Process View

The process view describes the runtime behavior of the application, including:

- Application initialization
- Repository selection
- Lazy loading and caching
- HTTP request processing
- Trail searching and filtering
- Sorting and pagination
- Individual trail detail requests
- Application health checks

![Process View](Process%20View.png)

[View PlantUML source](process.puml)

## 4. Physical View

The physical view describes the application's execution and deployment environment.

The application supports local development and containerized production execution using Docker and Gunicorn. The production application has also been deployed on an AWS EC2 instance.

The architecture separates the running web application from offline data import operations and maintains independent repository caches within each Gunicorn worker.

![Physical View](Physical%20View.png)

[View PlantUML source](physical.puml)

## 5. Scenario View (+1)

The scenario view describes how users and maintainers interact with the application.

Supported scenarios include:

- Browsing Colorado hiking trails
- Searching for trails by name or location
- Filtering trails by difficulty and listing type
- Sorting trails by available measurements
- Viewing individual trail details
- Accessing original trail data sources
- Checking application health
- Refreshing trail data through offline maintenance

![Scenario View](Scenario%20View.png)

[View PlantUML source](scenarios.puml)

## API and Code Documentation

The [API Reference](../colorado-trail-guide/API.md) provides documentation for the application's public Python classes, methods, properties, parameters, return values, exceptions, and Flask HTTP endpoints.

The API documentation includes:

| Component | Description |
| --- | --- |
| Application factory | Application initialization and dependency injection |
| Domain models | Trail, User, and Review classes |
| Factory | Trail creation and validation |
| Strategy | Interchangeable sorting implementations |
| Adapter | Conversion of external data into Trail objects |
| Composite | Combining multiple repositories |
| Repository | Data loading, storage, caching, and retrieval |
| Catalog service | Searching, filtering, sorting, and catalog summaries |
| Flask endpoints | HTTP routes and response behavior |
| Data import utilities | Offline COTREX data maintenance |

The API documentation complements the architectural diagrams by describing the interfaces and behavior of individual application components.

## Application Wiring and Data Lifecycle

[`create_app(repository=None)`](../colorado-trail-guide/trailguide/__init__.py) accepts a `TrailRepository` for dependency injection.

Without one, it checks for the featured-route and COTREX-segment JSON files, in that order. It wraps the available sources in `CombinedTrailRepository`, including when only one source is available.

If neither file exists, it uses `JsonTrailRepository` and the illustrative `trails.json` records.

The committed datasets contain 26 sourced complete routes and 30,340 GIS segments. A segment is an individual piece of the network, not a complete hiking itinerary.

`Trail.data_type`, `is_route`, and `is_segment` retain this distinction. Missing source measurements remain `None` and have explicit display labels.

Source repositories and the combined repository read and index data lazily on their first `all()` or `get()` call, then keep it in process memory.

Each Gunicorn worker has its own caches. The sample JSON repository instead rereads its file on every `all()` call and inherits the base linear `get()`.

`import_cotrex_trails.py` runs separately to refresh local segment data. Web requests make no COTREX API calls.

Production images bundle their data at build time, so refreshed files require rebuilding and restarting them.

## Design Patterns and Relationships

| Pattern | Implementation | Why it is used |
| --- | --- | --- |
| Strategy | `SortStrategy` and seven concrete sorts selected by `SORT_OPTIONS` | Changes ordering without changing search or filtering. Unknown sort keys fall back to featured order; unknown measurements sort last. |
| Adapter | `FeaturedHikingRouteAdapter` and `CotrexTrailAdapter` | Converts different source records into the same `Trail` model while preserving provenance, hiking permission, and listing type. |
| Composite | `CombinedTrailRepository` implements `TrailRepository` and aggregates ordered child repositories | Allows `TrailCatalog` to query one repository interface across multiple sources. Featured routes come first, and duplicate slugs raise an error. |
| Factory | `TrailFactory.create()` | Centralizes validation and construction of immutable `Trail` objects for adapters and the sample repository. |
| Repository | `TrailRepository` and its four implementations | Keeps storage and indexing out of Flask routes and catalog logic and allows injected test repositories. |

In the logical view:

- Hollow-triangle arrows indicate inheritance.
- Dashed arrows indicate dependencies.
- The hollow diamond indicates shared aggregation of child repositories.

The aggregation relationship does not imply that the composite constructs or exclusively owns those injected objects.

`User` and `Review` are unused extension models. There are no account or review endpoints.

## HTTP Behavior

The following HTTP endpoints are represented in the architectural views.

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Displays the trail catalog and supports searching, filtering, sorting, and pagination. |
| GET | `/trails/<slug>` | Displays an individual trail or returns HTTP 404 if the trail does not exist. |
| GET | `/health` | Returns the application health status without reading the catalog. |

### Trail Catalog

`GET /` searches name, region, park, and manager; filters by listing kind, difficulty (including unrated), and route shape; applies the selected sort; and displays 25 results per page.

The route trims search text to 100 characters, clamps the page, and obtains catalog counts and available route shapes from `summary()`.

### Trail Details

`GET /trails/<slug>` displays one listing or returns HTTP 404.

A detail page can link the browser to an available HTTPS source URL.

### Health Check

`GET /health` returns:

```json
{"status": "ok"}
```

The health endpoint does not require the catalog to be loaded.

## Deployment and Runtime

The production Dockerfile starts Gunicorn on `0.0.0.0:8000`.

The local `python -m trailguide` entry point uses Flask on `127.0.0.1`, with `PORT` defaulting to 8000.

`Dockerfile.course` defaults to `make check`.

GitHub Actions runs quality checks, then builds and smoke-tests both images.

Deployment is separate. The root README lists an EC2 HTTP endpoint, but the repository does not specify its host port, proxy, or TLS configuration.

For additional information, see the [Docker and CI/CD documentation](../colorado-trail-guide/CI-CD.md).

## Testing and Architectural Verification

The architectural components are supported by automated testing, including:

- Unit testing
- Pytest
- Hypothesis property-based testing
- Mocking and patching
- Statement coverage
- Static type checking
- Linting
- Security analysis
- Docker smoke testing

Dependency injection and abstract interfaces allow the application components to be tested independently of production data.

The recorded testing evidence demonstrates 53 passing tests and 100% statement coverage.

See the following resources for additional information:

- [Testing documentation](../colorado-trail-guide/TESTING.md)
- [Code quality documentation](../colorado-trail-guide/QUALITY.md)
- [Coverage evidence](../screenshots/coverage-100.png)
- [Automated test evidence](../screenshots/unit-tests-53.png)

## Regenerate the PNGs

From the repository root, with Docker running:

```bash
bash 4+1/render.sh
```

The script uses the official PlantUML 1.2026.10 image pinned by digest, validates all sources, renders into a temporary directory, and replaces the five existing PNGs only after all outputs exist.

It works from any directory and preserves the presentation image filenames.

Alternatively, install Java and download the PlantUML 1.2026.10 JAR from the [official release](https://github.com/plantuml/plantuml/releases/tag/v1.2026.10), with Graphviz available for the class and component layouts:

```bash
PLANTUML_JAR=/absolute/path/to/plantuml.jar bash 4+1/render.sh
```

After changing the sources, regenerate and inspect every affected PNG, then run the repository checks:

```bash
git diff --check
cd colorado-trail-guide
make check PYTHON=.venv/bin/python
```

## Related Documentation

- [Main Project README](../README.md)
- [API Reference](../colorado-trail-guide/API.md)
- [Application README](../colorado-trail-guide/README.md)
- [Testing Documentation](../colorado-trail-guide/TESTING.md)
- [Code Quality](../colorado-trail-guide/QUALITY.md)
- [Docker and CI/CD](../colorado-trail-guide/CI-CD.md)
- [Data Documentation](../colorado-trail-guide/ROUTES_DATA_GUIDE.md)
- [Team Contributions](../CONTRIBUTIONS.md)
- [Project Abstract](../abstract.txt)
