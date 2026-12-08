# Colorado Trail Guide

Colorado Mesa University — Object-Oriented Programming and Design Patterns, Fall 2026

Colorado Trail Guide is a Python and Flask web application for discovering Colorado hiking routes and trail segments. It demonstrates object-oriented design, reusable design patterns, automated testing, containerization, and collaborative software development.

## Project Overview

The application includes 26 sourced complete hiking routes and 30,340 named GIS trail segments from Colorado Trail Explorer (COTREX). Users can search by name, region, park, or land manager; filter by difficulty, listing type, and route shape; sort results by distance, elevation gain, difficulty, or name; and open individual trail details. Results are paginated at 25 listings per page.

Complete hiking routes and GIS segments are kept distinct. Missing measurements are displayed as unavailable rather than estimated. This project does not provide live trail conditions, navigation, user accounts, or review submission. Check the original source and land manager before hiking.

Read the [project abstract](abstract.txt) and the [data documentation](colorado-trail-guide/ROUTES_DATA_GUIDE.md) for more information.

## Team Members

| GitHub username | Role |
| --- | --- |
| [eggnox](https://github.com/eggnox) | Software development |
| [droethli](https://github.com/droethli) | Software development and deployment |
| [arierson](https://github.com/arierson) | Software development |

Individual responsibilities, implementation contributions, and cross-testing evidence are documented in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).

## Object-Oriented Design and Design Patterns

The application separates the Flask web layer, domain models, data repositories, and catalog services. The immutable `Trail` model encapsulates trail data and provides display properties. Abstract repository and sorting interfaces allow interchangeable implementations through inheritance and polymorphism. Dependency injection allows the application to be tested without relying on production data.

| Pattern | Implementation | Purpose |
| --- | --- | --- |
| Factory | `TrailFactory.create()` | Centralizes trail creation and validation. |
| Strategy | `SortStrategy` and seven concrete sorting classes | Allows sorting behavior to change independently of search logic. |
| Adapter | `CotrexTrailAdapter`, `FeaturedHikingRouteAdapter` | Converts different source data formats into a common `Trail` object. |
| Composite | `CombinedTrailRepository` | Combines multiple repositories behind one interface while preserving listing types. |
| Repository | `TrailRepository` and its concrete implementations | Separates data storage and lookup from the application and service layers. |

## How to Run

### Local development (Linux, WSL, macOS, or GitHub Codespaces)

From the repository root, run:

```bash
cd colorado-trail-guide
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make run
```

Open <http://127.0.0.1:8000> in a browser. In Codespaces, forward port 8000 from the Ports tab and open the forwarded URL. Stop the server with Ctrl+C. On native Windows, activate the environment using `.venv\Scripts\Activate.ps1` in PowerShell and run `python -m trailguide` instead of `make run`.

### Run with Docker

From `colorado-trail-guide/`, with Docker running:

```bash
docker build -t colorado-trail-guide:production .
docker run --rm -p 8000:8000 colorado-trail-guide:production
```

Open <http://localhost:8000>. The production container uses Gunicorn. The health endpoint is available at <http://localhost:8000/health>.

The course development image extends the official course container. See [Docker and CI/CD](colorado-trail-guide/CI-CD.md) for the pinned upstream revision and build instructions.

### AWS deployment

The Colorado Trail Guide application is deployed on
Amazon Web Services (AWS) using an EC2 instance.

Live application:
<http://ec2-184-169-235-8.us-west-1.compute.amazonaws.com/>

Screenshots of the deployed application are provided
in the Application Screenshots section below.

## How to Test

From the repository root, open the application directory and activate the virtual environment created above:

```bash
cd colorado-trail-guide
source .venv/bin/activate
make install
make test
make pytest
make coverage
make check
```

| Command | Purpose |
| --- | --- |
| `make test` | Runs unittest discovery. |
| `make pytest` | Runs the Pytest suite. |
| `make coverage` | Runs Pytest with statement coverage; requires 100%. |
| `make coverage-html` | Generates a coverage report at `htmlcov/index.html`. |
| `make typecheck` | Runs Mypy. |
| `make lint` | Runs Flake8. |
| `make security` | Runs Bandit on the application source. |
| `make check` | Runs coverage, type checking, linting, security analysis and compilation. |

The recorded test evidence shows 53 passing tests and 100% statement coverage at the time the screenshots were captured. Re-run the checks against the final commit before submission.

To smoke-test the production Docker image after building it:

```bash
bash scripts/docker-smoke-test.sh
```

### Manual testing

1. Open the homepage and confirm the catalog loads.
2. Search for `Palisade` and check the search results.
3. Select Complete hiking routes, Hard, and Out & Back; sort by most ascent.
4. Select GIS trail segments and Unrated to verify missing difficulty is handled correctly.
5. Open an individual trail and inspect its details and source link.
6. Navigate between result pages and verify active filters remain selected.
7. Open `/health` and verify the response is `{"status":"ok"}`.
8. Open a nonexistent trail URL and verify a 404 response.

See [Automated Testing](colorado-trail-guide/TESTING.md) and [Code Quality](colorado-trail-guide/QUALITY.md) for further details.

## Architecture and Documentation

The [4+1 architectural views](4+1/README.md) describe the classes, modules, runtime interactions, deployment, and user scenarios. Editable PlantUML sources and rendered diagrams are stored in `4+1/`.

| Document | Description |
| --- | --- |
| [Application README](colorado-trail-guide/README.md) | Application structure and data maintenance |
| [4+1 architecture](4+1/README.md) | Logical, developmental, process, physical, and scenario views |
| [Testing](colorado-trail-guide/TESTING.md) | Automated tests, Hypothesis, mocking, and cross-testing |
| [Code quality](colorado-trail-guide/QUALITY.md) | Coverage, typing, style, and security checks |
| [CI/CD](colorado-trail-guide/CI-CD.md) | Makefile, Docker images, and GitHub Actions |
| [Data guide](colorado-trail-guide/ROUTES_DATA_GUIDE.md) | COTREX data sources, filters, and limitations |
| [Team contributions](CONTRIBUTIONS.md) | Individual responsibilities and contributions |
| [API documentation](colorado-trail-guide/API.md) | Public classes, methods, parameters, return values, and web endpoints |

## Software Project Management

The team uses [GitHub Projects — Colorado Trail Guide Kanban Board](https://github.com/users/eggnox/projects/1) to organize work through Backlog, Ready, In Progress, In Review, and Done.

Development workflow:

1. Create and assign an issue.
2. Create an issue-specific branch.
3. Implement and test changes.
4. Commit and push incrementally.
5. Open a pull request and review the changes.
6. Merge approved changes into `main` and close the completed issue.

## Testing and Project Evidence

Additional evidence is stored in the [screenshots folder](screenshots/).

### Automated testing and coverage

![Passing automated tests](screenshots/unit-tests-53.png)

![Statement coverage](screenshots/coverage-100.png)

### Property-based testing and mocking

- [Hypothesis tests](screenshots/hypothesis-tests.png)
- [Mocking tests](screenshots/mocking-tests.png)
- [Make check](screenshots/make-check.png)

### Docker and CI/CD

- [Docker quality checks](screenshots/docker-quality-checks.png)
- [Docker smoke testing](screenshots/docker-smoke-test.png)
- [Successful CI/CD run](screenshots/cicd-success.png)
- [Pull request checks](screenshots/cicd-pull-request-checks.png)

### Project management

![Kanban board](screenshots/kanban-board.png)

- [Project collaborators](screenshots/project-collaborators.png)
- [Issue tracking](screenshots/project-issues.png)
- [Project management issue](screenshots/project-management-issue.png)

### Application screenshots

#### Homepage
The main interface allows users to browse and discover
Colorado hiking trails.

![Application Homepage](screenshots/AWS%20Homepage.png)

#### Trail Search
Users can search for trails by name or location.

![Trail Search](screenshots/AWS%20serach.png)

#### Trail Filtering
Users can filter and sort trails based on their preferences.

![Trail Filtering](screenshots/AWS%20Filtering.png)

#### Trail Details
Users can view individual trail information, including
distance, difficulty, elevation gain, and route type.

![Trail Details](screenshots/AWS%20Details.png)

## Final Deliverables and Grading

| Deliverable | Status |
| --- | --- |
| Team self-grade | Pending final team rubric score and justification |
| Judges' average score | Pending confirmation; mark not applicable if no judges' grades were provided |
| Final presentation | Pending confirmation of upload to `grades/` |
| Self-grading rubric PDF | Pending confirmation of upload to `grades/` |

Update this section with the actual scores and links once the final deliverables have been uploaded. Do not substitute estimated scores for the rubric results.
