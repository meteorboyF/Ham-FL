.PHONY: setup test smoke figures paper clean

setup:
	python -m venv .venv
	. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt -r requirements-dev.txt

test:
	pytest

smoke:
	python scripts/smoke_test.py

figures:
	python scripts/generate_figures.py

paper:
	cd paper && latexmk -pdf main.tex

clean:
	rm -rf .pytest_cache paper/build paper/*.aux paper/*.bbl paper/*.blg paper/*.log paper/*.out
