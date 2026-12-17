PYTHON ?= python3
VENV := .venv
VENV_PYTHON := $(VENV)/bin/python

.PHONY: all build clean distclean

all: build

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV)

$(VENV)/.dependencies: requirements.txt $(VENV_PYTHON)
	$(VENV_PYTHON) -m pip install -r requirements.txt
	touch $@

build: $(VENV)/.dependencies
	$(VENV_PYTHON) ./build.py

clean:
	rm -f *.ttf

distclean: clean
	rm -rf $(VENV)
