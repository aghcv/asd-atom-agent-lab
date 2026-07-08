.PHONY: smoke validate-example bundle clean

PYTHON ?= python3
DICTIONARY_VERSION ?= {{DICTIONARY_VERSION}}

smoke:
	$(PYTHON) tools/check_detector_project.py --project . --dictionary-version $(DICTIONARY_VERSION)

validate-example:
	$(PYTHON) tools/validate_atom_events.py examples/atom_events.example.jsonl

bundle:
	$(PYTHON) tools/package_detector_bundle.py --project . --out dist --name {{DETECTOR_ID}}-{{DETECTOR_VERSION}}

clean:
	rm -rf outputs tmp dist build __pycache__ .pytest_cache
