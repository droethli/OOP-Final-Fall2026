
# Code Quality and Static Analysis

## Overview

The Colorado Trail Guide uses automated testing,
coverage analysis, static type checking, style checking,
and security analysis to maintain software quality.

## Installation

Install all development dependencies:

```bash
python3 -m pip install -r requirements-dev.txt
```

## Quality Tools

| Tool | Purpose | Configuration |
| --- | --- | --- |
| Pytest | Automated testing | pytest.ini |
| Hypothesis | Property-based testing | requirements-dev.txt |
| Coverage | Statement coverage | .coveragerc |
| Mypy | Static type checking | mypy.ini |
| Flake8 | PEP 8 compliance | .flake8 |
| Autopep8 | Automated formatting | requirements-dev.txt |
| Bandit | Security analysis | .bandit |

## Run Quality Checks

### Automated Tests

```bash
make test
```

### Statement Coverage

```bash
python3 -m pytest --cov
```

The application requires 100% statement coverage across
all nine Python application modules.

Generate an HTML coverage report:

```bash
python3 -m pytest --cov --cov-report=html
```

Open `htmlcov/index.html` to inspect the report.

### Static Type Checking

```bash
python3 -m mypy
```

Mypy checks both application and test modules, including
the bodies of functions without complete type annotations.

### Code Style

```bash
python3 -m flake8 trailguide/ tests/
```

The project follows PEP 8 with a maximum line length
of 79 characters.

### Automated Formatting

```bash
python3 -m autopep8 --in-place --recursive trailguide/ tests/
```

Review formatting changes before committing.

### Security Analysis

```bash
python3 -m bandit -r trailguide/ --ini .bandit
```

Bandit scans application Python source code for common
security issues without suppressing individual findings.

Repository credentials and deployment security are
managed separately under Issue #14.

## Quality Improvement Results

| Metric | Before Phase 4 | After Phase 4 |
| --- | ---: | ---: |
| Passing tests | 35 | 53 |
| Statement coverage | 92.02% | 100% |
| Covered statements | 242 | 263 |
| Untested statements | 21 | 0 |
| Mypy errors with expanded configuration | 9 | 0 |
| Flake8 violations | 15 | 0 |
| Bandit findings | 0 | 0 |

## Additional Test Modules

- `test_factory.py`: TrailFactory creation and validation.
- `test_repository_validation.py`: Repository error handling.
- `test_app_initialization.py`: Repository selection and fallback.
- `test_main.py`: Application startup and import guard.

Phase 4 added 18 automated tests without removing
existing tests or excluding application modules from
coverage analysis.

## Coverage Progress

| Milestone | Coverage |
| --- | ---: |
| Initial baseline | 92.02% |
| TrailFactory tests | 94.30% |
| Repository validation tests | 96.20% |
| Flask initialization tests | 98.48% |
| Application entry point tests | 100% |

## Quality Requirements

Before submitting changes:

- All automated tests must pass.
- Statement coverage must remain at 100%.
- Mypy must report zero errors.
- Flake8 must report zero violations.
- Bandit findings must be reviewed and resolved.

## Evidence

Verification screenshots are stored in the root
repository's `screenshots/` directory.

## Related Issue

GitHub Issue #8: Code Coverage, Type Checking and
Code Quality.
