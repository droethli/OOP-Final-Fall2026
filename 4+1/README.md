# Colorado Trail Guide: 4+1 architectural views

These views describe the implementation in `colorado-trail-guide/trailguide/`.
The PlantUML files are the editable sources; the PNGs are their rendered copies.

| View | Source | Image | Focus |
| --- | --- | --- | --- |
| Logical | [logical.puml](logical.puml) | [Logical View.png](Logical%20View.png) | Domain classes, repositories, adapters, factory, and sorting strategies |
| Developmental | [developmental.puml](developmental.puml) | [Developmental View.png](Developmental%20View.png) | Modules, data files, tests, import CLI, Docker, and CI dependencies |
| Process | [process.puml](process.puml) | [Process View.png](Process%20View.png) | Startup, lazy loading, listing and detail requests, pagination, and health |
| Physical | [physical.puml](physical.puml) | [Physical View.png](Physical%20View.png) | Docker/Gunicorn runtime, per-worker caches, bundled JSON, and offline imports |
| Scenarios (+1) | [scenarios.puml](scenarios.puml) | [Scenario View.png](Scenario%20View.png) | Visitor interactions, health checks, and maintenance tasks |

The developmental view separates web modules, data access and domain models,
offline maintenance, and quality/delivery tooling. Arrows stay within each
area. Its dependency tables retain the shared imports, repository wiring,
test targets, and image dependencies that would otherwise connect those
areas with many overlapping lines. The import output repeats the segment
file reference; it is the same file shown in the data-access area.

## Application wiring and data lifecycle

[`create_app(repository=None)`](../colorado-trail-guide/trailguide/__init__.py)
accepts a `TrailRepository` for dependency injection. Without one, it checks
for the featured-route and COTREX-segment JSON files, in that order. It wraps
the available sources in `CombinedTrailRepository`, including when only one
source is available. If neither file exists, it uses `JsonTrailRepository`
and the illustrative `trails.json` records.

The committed datasets contain 26 sourced complete routes and 30,340 GIS
segments. A segment is an individual piece of the network, not a complete
hiking itinerary. `Trail.data_type`, `is_route`, and `is_segment` retain this
distinction. Missing source measurements remain `None` and have explicit
display labels.

Source repositories and the combined repository read and index data lazily
on their first `all()` or `get()` call, then keep it in process memory.
Each Gunicorn worker has its own caches. The sample JSON repository instead
rereads its file on every `all()` call and inherits the base linear `get()`.
`import_cotrex_trails.py` runs separately to refresh local segment data;
web requests make no COTREX API calls. Production images bundle their data
at build time, so refreshed files require rebuilding and restarting them.

## Design patterns and relationships

| Pattern | Implementation | Why it is used |
| --- | --- | --- |
| Strategy | `SortStrategy` and seven concrete sorts selected by `SORT_OPTIONS` | Change ordering without changing search or filtering. Unknown sort keys fall back to featured order; unknown measurements sort last. |
| Adapter | `FeaturedHikingRouteAdapter` and `CotrexTrailAdapter` | Convert different source records into the same `Trail` model while preserving provenance, hiking permission, and listing type. |
| Composite | `CombinedTrailRepository` implements `TrailRepository` and aggregates ordered child repositories | Let `TrailCatalog` query one repository interface across multiple sources. Featured routes come first, and duplicate slugs raise an error. |
| Factory | `TrailFactory.create()` | Centralize validation and construction of immutable `Trail` objects for adapters and the sample repository. |
| Repository | `TrailRepository` and its four implementations | Keep storage and indexing out of Flask routes and catalog logic; allow injected test repositories. |

In the logical view, hollow-triangle arrows indicate inheritance, dashed
arrows indicate dependencies, and the hollow diamond indicates shared
aggregation of child repositories. It does not imply that the composite
constructs or exclusively owns those injected objects. `User` and `Review`
are unused extension models; there are no account or review endpoints.

## HTTP behavior represented in the views

- `GET /` searches name, region, park, and manager; filters by listing kind,
  difficulty (including unrated), and route shape; applies the selected sort;
  and displays 25 results per page. The route trims search text to 100
  characters, clamps the page, and obtains catalog counts and available
  route shapes from `summary()`.
- `GET /trails/<slug>` displays one listing or returns 404. A detail page can
  link the browser to an available HTTPS source URL.
- `GET /health` returns `{"status": "ok"}` without reading the catalog.

The production Dockerfile starts Gunicorn on `0.0.0.0:8000`; the local
`python -m trailguide` entry point uses Flask on `127.0.0.1` with `PORT`
defaulting to 8000. `Dockerfile.course` defaults to `make check`.
GitHub Actions runs quality checks, then builds and smoke-tests both images.
Deployment is separate. The root README lists an EC2 HTTP endpoint, but
the repository does not specify its host port, proxy, or TLS configuration.

## Regenerate the PNGs

From the repository root, with Docker running:

```bash
bash 4+1/render.sh
```

The script uses the official PlantUML 1.2026.10 image pinned by digest,
validates all sources, renders into a temporary directory, and replaces the
five existing PNGs only after all outputs exist. It works from any directory
and preserves the presentation image filenames.

Alternatively, install Java and download the PlantUML 1.2026.10 JAR from the
[official release](https://github.com/plantuml/plantuml/releases/tag/v1.2026.10),
with Graphviz available for the class and component layouts:

```bash
PLANTUML_JAR=/absolute/path/to/plantuml.jar bash 4+1/render.sh
```

After changing the sources, regenerate and inspect every affected PNG,
then run the repository checks:

```bash
git diff --check
cd colorado-trail-guide
make check PYTHON=.venv/bin/python
```
