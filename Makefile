PYTHON ?= python3
VENV := .venv
VENV_PYTHON := $(VENV)/bin/python
FONT_DIR ?= $(HOME)/.local/share/fonts/sans-cerrif
FONTS := SansCerrifFaithful.ttf SansCerrifRefined.ttf SansCerrifMono.ttf

.PHONY: all build clean distclean install uninstall preview
all: build

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV)

$(VENV)/.dependencies: requirements.txt $(VENV_PYTHON)
	$(VENV_PYTHON) -m pip install -r requirements.txt
	touch $@

SansCerrifFaithful.ttf: build.py $(VENV)/.dependencies
	$(VENV_PYTHON) ./build.py faithful

SansCerrifRefined.ttf: build.py $(VENV)/.dependencies
	$(VENV_PYTHON) ./build.py refined

SansCerrifMono.ttf: build.py $(VENV)/.dependencies | SansCerrifRefined.ttf
	$(VENV_PYTHON) ./build.py mono

build: $(FONTS)

preview.svg: render_preview.py $(FONTS)
	$(VENV_PYTHON) ./render_preview.py

preview: preview.svg

clean:
	rm -f $(FONTS)

distclean: clean
	rm -rf $(VENV)

install: build
	mkdir -p "$(FONT_DIR)"
	cp $(FONTS) "$(FONT_DIR)/"
	fc-cache -f

uninstall:
	cd "$(FONT_DIR)" && rm -f $(FONTS)
	fc-cache -f
