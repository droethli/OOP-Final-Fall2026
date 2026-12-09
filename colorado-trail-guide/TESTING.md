# Automated Testing

The Colorado Trail Guide uses unittest, Pytest, Hypothesis, and unittest.mock to verify application behavior and object-oriented design. Tests cover Flask routes, domain object construction, repositories and adapters, sorting, filtering, application initialization, and entry-point behavior.

## Run Tests and Quality Checks

From the repository root:

```bash
cd colorado-trail-guide
python3 -m venv .venv
source .venv/bin/activate
make install
make test
make pytest
make coverage
make check
```

To run the advanced test modules independently:

```bash
python3 -m pytest tests/test_properties.py tests/test_mocking.py -v
```

## Verified Results

On December 8, 2026, `make check` on the main branch completed successfully.

| Quality Check | Result |
| --- | --- |
| Automated tests | 53/53 passed |
| Test execution time | 3.06 seconds |
| Statement coverage | 100% |
| Statements covered | 263/263 |
| Mypy | No issues in 19 source files |
| Flake8 | Passed |
| Bandit | No findings in scanned application source |
| Python compilation | Passed |

All automated code quality checks passed successfully.

These results do not establish that all possible application behaviors are tested or that the entire repository is free of credentials.

### Final Quality Verification

![Final Quality Checks](../screenshots/final-quality-checks.png)

### Automated Test Evidence

![Automated Tests](../screenshots/unit-tests-53.png)

### Coverage Evidence

![Statement Coverage](../screenshots/coverage-100.png)

## Test Modules

| Module | Tests | Focus |
| --- | ---: | --- |
| `test_app.py` | 4 | Flask application behavior |
| `test_app_initialization.py` | 2 | Repository selection and fallback |
| `test_cotrex_repository.py` | 3 | COTREX repository and adapter |
| `test_factory.py` | 8 | Factory creation and validation |
| `test_featured_routes.py` | 9 | Featured routes and repository composition |
| `test_main.py` | 3 | Application entry point |
| `test_mocking.py` | 6 | Mocking and patching |
| `test_properties.py` | 5 | Hypothesis property-based testing |
| `test_repository_validation.py` | 5 | Repository validation and errors |
| `test_service.py` | 8 | Catalog and sorting strategies |
| **Total** | **53** | |

## Hypothesis Property-Based Testing

File: `tests/test_properties.py`

Five tests generate collections of zero to 50 trails with varying distances, elevations, difficulties, and missing measurements.

Each property test is configured for up to 100 examples.

The properties tested include:

- Ascending and descending distance sorting.
- Ascending and descending elevation sorting.
- Unknown measurements appearing last.
- Preservation of trail records when sorting.
- Sorting without modifying the original input.
- Difficulty filtering returning matching trails.

Property-based testing allows the application to be tested against automatically generated inputs rather than relying exclusively on manually selected examples.

This helps verify behavior involving empty collections, duplicate measurements, missing measurements, and different difficulty ratings.

[Hypothesis Testing Evidence](../screenshots/hypothesis-tests.png)

## Mocking and Patching

File: `tests/test_mocking.py`

Mocking and patching isolate application components from external dependencies and filesystem operations.

The tests use Python's `unittest.mock` library to replace dependencies and verify interactions between application components.

| Test | Verified Behavior |
| --- | --- |
| `test_mock_repository_filter` | Filtering through a mocked repository |
| `test_mock_existing_trail` | Lookup of an existing trail |
| `test_mock_missing_trail` | Lookup of a missing trail |
| `test_patch_sorting_strategy` | Invocation of the selected sorting strategy |
| `test_patch_json_file` | JSON loading without actual filesystem access |
| `test_patch_invalid_json` | Malformed JSON handling |

Mocking allows the catalog service, repository implementations, and sorting strategies to be tested independently.

[Mocking and Patching Evidence](../screenshots/mocking-tests.png)

## Factory and Repository Testing

Factory testing verifies valid trail construction and input validation.

Repository testing verifies source-data conversion, hiking permissions, duplicate-slug detection, invalid JSON structures, repository initialization, and fallback behavior.

The combined repository is tested to ensure complete hiking routes and GIS segments can be accessed through a common repository interface.

## Flask Application Testing

Application tests verify:

- Trail catalog requests.
- Search and difficulty filtering.
- Sorting behavior.
- Individual trail detail pages.
- HTTP 404 responses for missing trails.
- Health endpoint responses.
- Repository initialization and fallback behavior.
- Application startup and port configuration.

## Individual Cross-Testing

The final project requires each team member to implement a class module, write a test module, and write at least one test module for another team member's class.

The following records are based on Git commit history through the issue #10 merge on December 8, 2026.

Unverified work is not represented as complete.

### eggnox

#### Class Modules Implemented

- `trailguide/factory.py`
- `trailguide/combined_repository.py`
- `trailguide/cotrex_repository.py`
- `trailguide/featured_routes_repository.py`

The Factory implementation was introduced in commit `519a56f`.

The combined repository, COTREX repository, and featured-route repository were introduced in commit `2b0b208`.

#### Test Modules Implemented

| Test Module | Commit Adding Module |
| --- | --- |
| `tests/test_service.py` | `ebf825b` |
| `tests/test_cotrex_repository.py` | `2b0b208` |
| `tests/test_featured_routes.py` | `2b0b208` |
| `tests/test_properties.py` | `5eaa200` |
| `tests/test_mocking.py` | `94ca11a` |
| `tests/test_factory.py` | `6206193` |
| `tests/test_repository_validation.py` | `8638d1c` |
| `tests/test_app_initialization.py` | `eed18fa` |
| `tests/test_main.py` | `e9303f3` |

#### Cross-Testing Contributions

The following classes were originally implemented by droethli and subsequently tested by eggnox:

- `TrailCatalog`
- `SortStrategy`
- `FeaturedSort`
- `ShortestSort`
- `LeastClimbSort`
- Additional concrete sorting strategies.
- Original repository behavior.

Cross-testing is demonstrated through:

- `tests/test_service.py`
- `tests/test_properties.py`
- `tests/test_mocking.py`

The original service, sorting, and repository implementations were introduced in droethli's commit `9ed7d45`.

Additional catalog and sorting tests were committed in `893bf7b` and `66a8bcf`.

#### Individual Testing Commit Evidence

| Commit | Contribution |
| --- | --- |
| `519a56f` | Factory class implementation |
| `ebf825b` | TrailCatalog test setup |
| `893bf7b` | TrailCatalog unit tests |
| `66a8bcf` | Sorting strategy unit tests |
| `2b0b208` | Repository implementations and associated tests |
| `5eaa200` | Hypothesis property-based testing |
| `94ca11a` | Mocking and patching |
| `6206193` | Factory validation tests |
| `8638d1c` | Repository validation tests |
| `eed18fa` | Application initialization tests |
| `e9303f3` | Application entry-point testing and coverage enforcement |

### droethli

#### Verified Class Modules

- `trailguide/models.py`
- `trailguide/repository.py`
- `trailguide/service.py`

#### Verified Test Module

- `tests/test_app.py`

#### Commit Evidence

| Commit | Contribution |
| --- | --- |
| `9ed7d45` | Original Flask application, domain models, repository interface, catalog service, sorting strategies, and application tests |

Cross-testing a class implemented by another team member remains pending verification.

### arierson

Commit `4f4e96c` documents an abstract contribution.

No authored class module or test module is visible in the reviewed application and test directory history.

Additional class implementation, test module, and cross-testing contributions remain pending verification.

### Team Cross-Testing Summary

| Team Member | Class Module | Test Module | Cross-Testing |
| --- | --- | --- | --- |
| eggnox | Verified | Verified | Verified |
| droethli | Verified | Verified | Pending verification |
| arierson | Pending verification | Pending verification | Pending verification |

See [CONTRIBUTIONS.md](../CONTRIBUTIONS.md) for additional project responsibilities, individual contributions, and commit evidence.

Update these records when additional contribution evidence becomes available.

## Continuous Integration

GitHub Actions automatically executes application quality checks and Docker verification.

The quality pipeline includes:

- Automated unit testing.
- Hypothesis property-based testing.
- Mocking and patching.
- Statement coverage enforcement.
- Mypy static type checking.
- Flake8 linting.
- Bandit security analysis.
- Python compilation.
- Docker smoke testing.

[Successful CI/CD Evidence](../screenshots/cicd-success.png)

## Related Documentation

| Document | Description |
| --- | --- |
| [API Reference](API.md) | Public application classes and interfaces |
| [Code Quality](QUALITY.md) | Coverage and static analysis |
| [Docker and CI/CD](CI-CD.md) | Automated development and deployment checks |
| [4+1 Architecture](../4+1/README.md) | Architectural views and system design |
| [Team Contributions](../CONTRIBUTIONS.md) | Individual contribution records |
| [Root README](../README.md) | Project overview and final deliverables |
f
Related GitHub issue: #7 — Advanced Unit Testing, Hypothesis and Mocking.
