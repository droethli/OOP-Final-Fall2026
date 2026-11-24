
PYTHON ?= python3

.PHONY: help install run test pytest coverage coverage-html \
        typecheck lint format security compile check clean

help:
	@echo "Colorado Trail Guide - Development Commands"
	@echo ""
	@echo "make install        Install development dependencies"
	@echo "make run            Start the application"
	@echo "make test           Run unittest tests"
	@echo "make pytest         Run Pytest tests"
	@echo "make coverage       Run tests with coverage enforcement"
	@echo "make coverage-html  Generate HTML coverage report"
	@echo "make typecheck      Run Mypy"
	@echo "make lint           Run Flake8"
	@echo "make format         Format Python source files"
	@echo "make security       Run Bandit security analysis"
	@echo "make compile        Check Python compilation"
	@echo "make check          Run all quality checks"
	@echo "make clean          Remove generated artifacts"

install:
	$(PYTHON) -m pip install -r requirements-dev.txt

run:
	$(PYTHON) -m trailguide

test:
	$(PYTHON) -m unittest discover -s tests -v

pytest:
	$(PYTHON) -m pytest -v

coverage:
	$(PYTHON) -m pytest --cov --cov-report=term-missing

coverage-html:
	$(PYTHON) -m pytest --cov --cov-report=html

typecheck:
	$(PYTHON) -m mypy

lint:
	$(PYTHON) -m flake8 trailguide/ tests/

format:
	$(PYTHON) -m autopep8 --in-place --recursive trailguide/ tests/

security:
	$(PYTHON) -m bandit -r trailguide/ --ini .bandit

compile:
	$(PYTHON) -m compileall -q trailguide

check: coverage typecheck lint security compile
	@echo ""
	@echo "All code quality checks passed successfully."

clean:
	rm -rf .pytest_cache .mypy_cache .hypothesis
	rm -rf htmlcov .coverage coverage.xml
	find trailguide tests -type d -name __pycache__ -prune -exec rm -rf {} +
