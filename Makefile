PYTHON    ?= python3
DOCS_LANG ?= en
PORT      ?= 8000

.PHONY: help install check html site site-fast serve clean

help:
	@echo "make install    Install documentation dependencies"
	@echo "make check      Verify that all language trees have the same pages"
	@echo "make html       Build one language quickly (DOCS_LANG=en|de|it) into _build/<lang>"
	@echo "make site       Build the full site (all languages, versions, downloads) into _site/"
	@echo "make site-fast  Same as 'site' but without PDF/EPUB/HTML ZIP"
	@echo "make serve      Serve _site/ at http://localhost:$(PORT)/"
	@echo "make clean      Remove build output"

install:
	$(PYTHON) -m pip install -r docs/requirements.txt

check:
	$(PYTHON) tools/check_structure.py

html:
	$(PYTHON) -m sphinx -W --keep-going -b html docs/$(DOCS_LANG) _build/$(DOCS_LANG)

site: check
	$(PYTHON) tools/build_site.py

site-fast: check
	$(PYTHON) tools/build_site.py --no-downloads

serve:
	$(PYTHON) -m http.server $(PORT) --directory _site

clean:
	rm -rf _build _site
