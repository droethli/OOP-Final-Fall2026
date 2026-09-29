PYTHON ?= python3

.PHONY: run test check
run:
	$(PYTHON) -m trailguide

test:
	$(PYTHON) -m unittest discover -s tests -v

check: test
	$(PYTHON) -m compileall -q trailguide
