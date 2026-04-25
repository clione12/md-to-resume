.PHONY: install html pdf clean

VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
INPUT ?= examples/resume-template.md
OUTPUT_DIR ?= generated

install:
	python3 -m venv $(VENV)
	$(PIP) install -r requirements.txt

html:
	$(PYTHON) resume_creator.py --input $(INPUT) --output-dir $(OUTPUT_DIR)

pdf:
	$(PYTHON) resume_creator.py --input $(INPUT) --output-dir $(OUTPUT_DIR) --pdf

clean:
	rm -rf $(OUTPUT_DIR)
