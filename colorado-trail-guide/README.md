# Colorado Trail Guide

A small Python web app demonstrating object-oriented design for a Colorado trail guide. It uses the supplied OOP and design patterns repository as a structural reference: domain objects in separate modules, an abstract base class, a Strategy for ordering results, a Makefile, and a Dockerfile. The code is newly written for this project.

## Run locally (WSL, Linux, or macOS)

```bash
cd colorado-trail-guide
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make run
```

Open `http://127.0.0.1:8000`. In WSL, open the same address in your Windows browser. Stop the server with Ctrl+C. On Windows without WSL, activate the environment with `.venv\Scripts\activate` and run `python -m trailguide`.

## Run with Docker

```bash
docker build -t colorado-trail-guide .
docker run --rm -p 8000:8000 colorado-trail-guide
```

Run checks using `make check` after installing requirements. The tests cover trail search, difficulty filtering, sorting, the detail page, a missing trail, and the health route.

## Where to change the app

| Goal | File |
| --- | --- |
| Edit sample trails, region names, route descriptions, and figures | `trailguide/data/trails.json` |
| Change the structure of a trail, or add account and review fields | `trailguide/models.py` |
| Change filtering and route selection behavior | `trailguide/service.py` |
| Change storage to a database later | `trailguide/repository.py` |
| Change web routes and dependency wiring | `trailguide/__init__.py` |
| Change page content and layout | `trailguide/templates/` |
| Change colors, spacing, and visual style | `trailguide/static/styles.css` |

The current pages include search, difficulty filtering, sorting, and individual trail details. `Trail` encapsulates route information; `TrailCatalog` works with a `TrailRepository` interface; `JsonTrailRepository` reads the sample JSON; and the sorting classes implement a small Strategy pattern. The `User` and `Review` models are starting points for later account and review features. They are not exposed as working features yet. A Factory pattern is unnecessary until there are genuinely different route types to construct.

This version has no live trail conditions, alerts, Observer pattern, maps, login, or review submission. The JSON entries and distances are illustrative demo information. Confirm official trail data and access rules before releasing this to hikers. The app does not claim to provide navigation or current safety information.

## Later AWS deployment

The container runs Gunicorn on port 8000 and includes a `/health` endpoint, so it can be deployed behind an AWS load balancer with ECS/Fargate or another container platform. Set up a domain, TLS, and production monitoring when deploying. Replace the JSON repository with a persistent database before adding user accounts or submitted reviews. No AWS account, keys, or deployment are required to develop this starter.

## Importing real COTREX trail segments

The application automatically selects `CotrexTrailRepository` when
`trailguide/data/cotrex_hiking_segments.json` exists. Otherwise it uses the
four illustrative records in `trailguide/data/trails.json`.

From `colorado-trail-guide/`, with the import script in the same directory:

```bash
python3 import_cotrex_trails.py --limit 100 --output-dir trailguide/data
python3 -m unittest discover -s tests -v
python3 -m trailguide
```

Once the limited import and app work, re-run **without** `--limit` to download
all records. The import process requires network access; the app itself reads
the saved JSON and makes no COTREX API requests per page view. Only records
explicitly marked `hiking_allowed: yes` are included. The data files can be
large; avoid committing the full source dump unnecessarily.

COTREX's exported data describes individual GIS **segments**, not certified
end-to-end hikes. Their displayed mileage is *segment length*. Missing fields
such as park, difficulty, route type, and elevation gain remain unavailable;
we do not fabricate values. Search supports trail name and land manager,
with 25 results per page. A later milestone is constructing verified routes
from the segments and adding actual route-level statistics.
