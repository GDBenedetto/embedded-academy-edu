"""Central registry for project metadata, languages and versions.

Every language tree (docs/<lang>/conf.py) and the site build tooling
(tools/build_site.py) read from this file, so adding a language or a version
only requires a change here plus the corresponding source tree.
"""

PROJECT_NAME = "Embedded Academy"
AUTHOR = "GDBenedetto"
COPYRIGHT_YEAR = "2026"

GITHUB_USER = "GDBenedetto"
GITHUB_REPO = "embedded-academy-edu"
GITHUB_URL = f"https://github.com/{GITHUB_USER}/{GITHUB_REPO}"

# Planned Read the Docs project (not active yet).
RTD_SLUG = "embedded-academy-edu"
RTD_PROJECT_URL = f"https://app.readthedocs.org/projects/{RTD_SLUG}/"
RTD_ACTIVE = False

# Order defines the order in the language selector.
LANGUAGES = {
    "en": "English",
    "de": "Deutsch",
    "it": "Italiano",
}
DEFAULT_LANGUAGE = "en"

# Order defines the order in the version selector.
# "path" is the location of a version relative to the site root on GitHub Pages.
VERSIONS = {
    "latest": {"path": ""},
    "stable": {"path": "stable/"},
}
DEFAULT_VERSION = "latest"

# Local duplicate backup files are excluded from Sphinx and structural checks.
EXCLUDED_SOURCE_FILES = ("index 2.rst",)

# Download formats offered per language and version.
DOWNLOAD_FORMATS = {
    "pdf": "PDF",
    "epub": "EPUB",
    "zip": "HTML ZIP",
}


def download_basename(language):
    return f"embedded-academy-{language}"
