
# Automated Testing

## Overview

The Colorado Trail Guide uses unittest, Pytest, Hypothesis,
and unittest.mock to verify application functionality and
object-oriented design.

## Install Testing Dependencies

```bash
python3 -m pip install -r requirements-dev.txt
```

## Run All Tests

```bash
make test
```

Alternatively:

```bash
python3 -m pytest tests/ -v
```

## Test Results

| Category | Tests Passed |
| --- | ---: |
| Original unit tests | 24 |
| Hypothesis property-based tests | 5 |
| Mocking and patching tests | 6 |
| Total | 35 |

All 35 automated tests passed during Phase 3 verification.

## Property-Based Testing

File: `tests/test_properties.py`

Hypothesis automatically generates trail collections with
different distances, elevations, difficulties, and missing
measurements.

Properties tested:

- Ascending and descending distance sorting.
- Ascending and descending elevation sorting.
- Unknown measurements appear last.
- Sorting preserves all original trails.
- Sorting does not modify the original collection.
- Difficulty filtering returns matching trails.

Each property test is configured for up to 100 examples.

## Mocking and Patching

File: `tests/test_mocking.py`

Mocking and patching isolate application components from
their dependencies.

Tests cover:

- Mocked repository filtering.
- Existing trail lookup.
- Missing trail lookup.
- Sorting strategy invocation.
- JSON loading without filesystem access.
- Invalid JSON handling.

## Individual Cross-Testing

### eggnox

Class implementation:

- `trailguide/factory.py`
- TrailFactory
- COTREX and featured-route repository adapters.

Cross-tested classes originally implemented by droethli:

- TrailCatalog
- SortStrategy
- FeaturedSort
- ShortestSort
- LeastClimbSort

Test modules:

- `tests/test_properties.py`
- `tests/test_mocking.py`

Original class implementation reference: `9ed7d45`.

Factory implementation references:

- `519a56f`
- `2b650fd`
- `d1e0d1f`
- `8b6469e`

## Team Cross-Testing

Additional team member cross-testing contributions will
be documented as they are confirmed and completed.

## Related Issue

GitHub Issue #7: Advanced Unit Testing, Hypothesis and Mocking.
