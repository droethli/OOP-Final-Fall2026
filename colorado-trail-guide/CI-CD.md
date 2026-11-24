
# Docker and CI/CD Automation

## Overview

The Colorado Trail Guide uses Docker, Makefile automation,
and GitHub Actions to provide consistent development,
testing, and application execution environments.

## Docker Environments

| Configuration | Purpose |
| --- | --- |
| Dockerfile | Production website using Gunicorn |
| Dockerfile.course | Course development and testing environment |
| .dockerignore | Restricts the Docker build context |

The development container extends the official course container:

https://github.com/rambasnet/course-container

Upstream commit:

`d632c9d92d9e9036b73ba8bfd57f659a03485d20`

## Build the Course Container

Run these commands from the colorado-trail-guide directory.

```bash
COURSE_DIR=$(mktemp -d)

git clone https://github.com/rambasnet/course-container.git \
    "$COURSE_DIR"

git -C "$COURSE_DIR" checkout \
    d632c9d92d9e9036b73ba8bfd57f659a03485d20

docker build \
    -t colorado-trail-course-base:d632c9d \
    "$COURSE_DIR"

docker build \
    -f Dockerfile.course \
    -t colorado-trail-guide:course .
```

## Run Quality Checks Inside Docker

```bash
docker run --rm colorado-trail-guide:course
```

The container automatically executes `make check`.

## Build and Run the Production Website

```bash
docker build -t colorado-trail-guide:production .

docker run --rm -p 8000:8000 \
    colorado-trail-guide:production
```

Open http://localhost:8000 to access the website.

## Docker Smoke Testing

Verify production application execution:

```bash
./scripts/docker-smoke-test.sh
```

Verify application execution in the course container:

```bash
./scripts/docker-smoke-test.sh \
    colorado-trail-guide:course \
    gunicorn --bind 0.0.0.0:8000 \
    'trailguide:create_app()'
```

The smoke tests verify:

- Gunicorn server startup.
- Health endpoint response.
- Homepage availability.
- Trail search endpoint availability.
- Automatic container cleanup.

## Makefile Automation

| Command | Purpose |
| --- | --- |
| make help | Display available commands |
| make install | Install development dependencies |
| make run | Start the application |
| make test | Run unittest tests |
| make pytest | Run Pytest |
| make coverage | Enforce statement coverage |
| make coverage-html | Generate HTML coverage report |
| make typecheck | Run Mypy |
| make lint | Run Flake8 |
| make format | Format Python files |
| make security | Run Bandit |
| make compile | Verify Python compilation |
| make check | Execute all quality checks |
| make clean | Remove generated artifacts |

## GitHub Actions

Workflow location:

`.github/workflows/ci.yml`

The workflow executes automatically on pushes and pull
requests targeting main. Manual execution is also configured.

### Job 1: Automated Code Quality

1. Check out the repository.
2. Configure Python 3.14.
3. Install dependencies.
4. Execute automated tests and coverage analysis.
5. Run Mypy.
6. Run Flake8.
7. Run Bandit.
8. Verify Python compilation.
9. Generate and upload the HTML coverage report.

### Job 2: Docker Build and Verification

This job requires successful completion of Job 1.

1. Retrieve the official course container.
2. Build the course base image.
3. Build the project development image.
4. Run quality checks inside Docker.
5. Build the production image.
6. Execute production HTTP smoke tests.
7. Execute course container HTTP smoke tests.

The workflow verifies builds and application execution.
Live production deployment remains a separate process.

## Verification Results

| Metric | Result |
| --- | --- |
| Automated tests | 53/53 passed |
| Statement coverage | 100% |
| Covered statements | 263/263 |
| Mypy errors | 0 |
| Flake8 violations | 0 |
| Bandit findings | 0 |
| Course Docker build | Passed |
| Production Docker build | Passed |
| Docker HTTP smoke tests | Passed |
| Initial GitHub Actions workflow | Passed |
| Successful CI/CD jobs | 2/2 |
| Initial workflow duration | 3m 19s |
| HTML coverage artifact | Generated |

## Evidence

Verification screenshots are stored in the root
repository's screenshots directory.

## Related Issue

GitHub Issue #9: Docker, Makefile and CI/CD Automation.
