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

Open <http://127.0.0.1:8000> in a browser.

In Codespaces, forward port 8000 from the Ports tab and open the forwarded URL. Stop the server with Ctrl+C.

On native Windows, activate the environment using `.venv\Scripts\Activate.ps1` in PowerShell and run `python -m trailguide` instead of `make run`.

### Run with Docker

From `colorado-trail-guide/`, with Docker running:

```bash
docker build -t colorado-trail-guide:production .
docker run --rm -p 8000:8000 colorado-trail-guide:production
```

Open <http://localhost:8000>.

The production container uses Gunicorn. The health endpoint is available at <http://localhost:8000/health>.

The course development image extends the official course container. See [Docker and CI/CD](colorado-trail-guide/CI-CD.md) for the pinned upstream revision and build instructions.

### AWS Deployment

The Colorado Trail Guide application has been deployed on Amazon Web Services (AWS) using an EC2 instance.

Application endpoint:

<http://ec2-184-169-235-8.us-west-1.compute.amazonaws.com/>

Screenshots of the deployed application are provided in the Application Screenshots section below.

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
| `make check` | Runs coverage, type checking, linting, security analysis, and compilation. |

The recorded test evidence shows 53 passing tests and 100% statement coverage at the time the screenshots were captured.

To smoke-test the production Docker image after building it:

```bash
bash scripts/docker-smoke-test.sh
```

### Manual Testing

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

The application follows the 4+1 architectural view model to document the system from multiple perspectives.

The [4+1 architectural views](4+1/README.md) describe the classes, modules, runtime interactions, deployment, and user scenarios. Editable PlantUML sources and rendered diagrams are stored in `4+1/`.

### Architectural Views

| View | Description |
| --- | --- |
| Logical View | Documents the classes, relationships, inheritance, and implemented design patterns. |
| Developmental View | Documents the organization of source code, modules, dependencies, and development tools. |
| Process View | Documents application initialization, request processing, searching, filtering, sorting, and pagination. |
| Physical View | Documents the deployment environment, Docker containers, web server, and AWS infrastructure. |
| Scenario View (+1) | Documents user interactions and supported application use cases. |

All five architectural views are available in the [architecture directory](4+1/).

### API Documentation

The [API reference](colorado-trail-guide/API.md) documents the application's public Python classes, methods, properties, parameters, return values, exceptions, and Flask HTTP endpoints.

The API documentation covers:

- Domain models and properties
- Trail creation and validation
- Factory design pattern
- Adapter design pattern
- Repository implementations
- Composite design pattern
- Sorting strategies
- Catalog services
- Flask application and HTTP endpoints
- Offline data import utilities

### Documentation Directory

| Document | Description |
| --- | --- |
| [Application README](colorado-trail-guide/README.md) | Application structure and data maintenance |
| [4+1 Architecture](4+1/README.md) | Logical, developmental, process, physical, and scenario views |
| [API Documentation](colorado-trail-guide/API.md) | Public classes, methods, parameters, return values, exceptions, and HTTP endpoints |
| [Testing](colorado-trail-guide/TESTING.md) | Automated tests, Hypothesis, mocking, and cross-testing |
| [Code Quality](colorado-trail-guide/QUALITY.md) | Coverage, typing, style, and security checks |
| [CI/CD](colorado-trail-guide/CI-CD.md) | Makefile, Docker images, and GitHub Actions |
| [Data Guide](colorado-trail-guide/ROUTES_DATA_GUIDE.md) | COTREX data sources, filters, and limitations |
| [Team Contributions](CONTRIBUTIONS.md) | Individual responsibilities and contributions |

## Software Project Management

The team uses [GitHub Projects — Colorado Trail Guide Kanban Board](https://github.com/users/eggnox/projects/1) to organize work through Backlog, Ready, In Progress, In Review, and Done.

The development workflow consists of:

1. Create and assign an issue.
2. Create an issue-specific branch.
3. Implement and test changes.
4. Commit and push incrementally.
5. Open a pull request and review the changes.
6. Merge approved changes into `main` and close the completed issue.

Individual team member contributions and cross-testing responsibilities are documented in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).

## Testing and Project Evidence

Additional evidence is stored in the [screenshots folder](screenshots/).

### Automated Testing and Coverage

The application uses automated unit testing, Pytest, Hypothesis property-based testing, and mocking to verify application behavior.

The recorded test results demonstrate 53 passing tests and 100% statement coverage.

![Passing automated tests](screenshots/unit-tests-53.png)

![Statement coverage](screenshots/coverage-100.png)

### Property-Based Testing and Mocking

Hypothesis is used to verify application properties across generated inputs. Mocking and patching allow components to be tested independently of external dependencies.

- [Hypothesis tests](screenshots/hypothesis-tests.png)
- [Mocking tests](screenshots/mocking-tests.png)
- [Make check](screenshots/make-check.png)

### Docker and CI/CD

Docker provides reproducible development and production environments. GitHub Actions automates testing, code quality checks, and container verification.

- [Docker quality checks](screenshots/docker-quality-checks.png)
- [Docker smoke testing](screenshots/docker-smoke-test.png)
- [Successful CI/CD run](screenshots/cicd-success.png)
- [Pull request checks](screenshots/cicd-pull-request-checks.png)

### Project Management

The team uses GitHub Issues, GitHub Projects, branches, commits, and pull requests to organize collaborative development.

![Kanban board](screenshots/kanban-board.png)

- [Project collaborators](screenshots/project-collaborators.png)
- [Issue tracking](screenshots/project-issues.png)
- [Project management issue](screenshots/project-management-issue.png)

### Application Screenshots

The following screenshots demonstrate the Colorado Trail Guide application's core functionality in its AWS deployment environment.

#### Homepage

The main interface allows users to browse and discover Colorado hiking trails.

![Application Homepage](screenshots/AWS%20Homepage.png)

#### Trail Search

Users can search for trails by name or location.

![Trail Search](screenshots/AWS%20Search.png)

#### Trail Filtering

Users can filter and sort trails based on their preferences, including difficulty, route type, distance, and elevation gain.

![Trail Filtering](screenshots/AWS%20Filtering.png)

#### Trail Details

Users can view individual trail information, including distance, difficulty, elevation gain, route type, and available source information.

![Trail Details](screenshots/AWS%20Details.png)

### Final Verification Evidence

The final application quality checks completed successfully
on December 8, 2026.

- 53 automated tests passed.
- 100% statement coverage across 263 statements.
- Mypy, Flake8, and Bandit checks passed.
- Python compilation passed.

![Final Quality Checks](screenshots/final-quality-checks.png)

### Complete Hiking Routes

The application supports filtering complete hiking routes
separately from individual COTREX GIS trail segments.

![Complete Hiking Routes](screenshots/AWS%20Complete.png)

### AWS Health Verification

The deployed application's health endpoint confirms that
the web server is running and responding successfully.

![AWS Health Check](screenshots/AWS%20Health.png)

### Final GitHub Actions Verification

GitHub Actions provides automated testing, code quality
checks, and Docker verification.

![GitHub Actions](screenshots/Actions.png)

### Updated Kanban Board

The project board documents the team's development progress,
completed tasks, and remaining project responsibilities.

![Updated Kanban Board](screenshots/final-kanban-board.png)

## Final Deliverables and Grading

| Deliverable | Result |
| --- | --- |
| Team self-grade | 99/100 (including bonus points) |
| Judges' average score | Pending confirmation |
| Final presentation | [Project Presentation](grades/Final-Presentation.pdf) |
| Self-grading rubric | [Completed Rubric](grades/Self-Grading-Rubric.pdf) |

The team self-grading rubric includes scores and written
justifications for all ten technical requirements and the
additional bonus category.

Individual contributions and supporting commit references
are documented in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
