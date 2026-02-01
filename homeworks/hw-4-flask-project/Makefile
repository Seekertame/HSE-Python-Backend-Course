PIP := venv/bin/pip
PYTHON := venv/bin/python
TESTS := venv/bin/pytest -v ./test_controllers.py

venv:
	python3 -m venv venv

install:
	$(PIP) install -r requirements.txt

run:
	$(PYTHON) server.py

test:
	${TESTS}

clear:
	rm -rf venv
