.PHONY: setup test run

setup:
	python -m pip install -e .

test:
	pytest -q

run:
	python scripts/run_all.py
