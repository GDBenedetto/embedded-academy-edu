"""Sphinx configuration shared by all language trees.

Each ``docs/<lang>/conf.py`` calls :func:`make_config` with its language code.
This module stays independent of the hosting platform: the GitHub Pages build
script only passes optional environment variables (``EA_VERSION``,
``EA_DOWNLOADS``), and on Read the Docs the native flyout is used instead.
"""

import json
import os

import site_config as sc

SHARED_DIR = os.path.dirname(os.path.abspath(__file__))

ON_RTD = os.environ.get("READTHEDOCS") == "True"
CURRENT_VERSION = (
    os.environ.get("EA_VERSION")
    or os.environ.get("READTHEDOCS_VERSION")
    or sc.DEFAULT_VERSION
)
FULL_SITE_BUILD = os.environ.get("EA_FULL_SITE") == "1"
DOWNLOADS_BUILT = FULL_SITE_BUILD and os.environ.get("EA_DOWNLOADS") == "1"
AVAILABLE_PAGES_BY_VERSION = json.loads(
    os.environ.get("EA_AVAILABLE_PAGES", "{}")
)

# Interface strings used by the custom templates. Strings already provided by
# Sphinx or the theme (e.g. "Versions", "Search") are translated by them.
UI_STRINGS = {
    "en": {
        "on_this_page": "On this page",
        "languages": "Languages",
        "flyout_label": "Versions, languages and downloads",
        "project_links": "Project links",
        "planned": "planned",
        "unavailable": "unavailable",
        "downloads_unavailable": "Downloads are only available in the published site build.",
        "hosted_on": "Hosted on",
    },
    "de": {
        "on_this_page": "Auf dieser Seite",
        "languages": "Sprachen",
        "flyout_label": "Versionen, Sprachen und Downloads",
        "project_links": "Projektlinks",
        "planned": "geplant",
        "unavailable": "nicht verfügbar",
        "downloads_unavailable": "Downloads sind nur in der veröffentlichten Website verfügbar.",
        "hosted_on": "Gehostet auf",
    },
    "it": {
        "on_this_page": "In questa pagina",
        "languages": "Lingue",
        "flyout_label": "Versioni, lingue e download",
        "project_links": "Link del progetto",
        "planned": "pianificato",
        "unavailable": "non disponibile",
        "downloads_unavailable": "I download sono disponibili solo nel sito pubblicato.",
        "hosted_on": "Ospitato su",
    },
}


def _flyout_context(app, pagename, templatename, context, doctree):
    """Compute relative links for the GitHub Pages flyout menu."""
    language = app.config.language
    lang_root = "../" * pagename.count("/")
    version_path = sc.VERSIONS.get(CURRENT_VERSION, {"path": ""})["path"]
    site_root = lang_root + "../" + "../" * version_path.count("/")
    page = f"{pagename}.html"
    if FULL_SITE_BUILD:
        pages_by_version = {
            version: {
                code: set(docnames)
                for code, docnames in languages.items()
            }
            for version, languages in AVAILABLE_PAGES_BY_VERSION.items()
        }
    else:
        # A standalone Sphinx build contains only its current language/version.
        pages_by_version = {CURRENT_VERSION: {language: {pagename}}}

    context["ea_flyout"] = {
        "enabled": not ON_RTD,
        "current_language": language,
        "current_version": CURRENT_VERSION,
        "languages": [
            {
                "code": code,
                "name": name,
                "url": f"{site_root}{version_path}{code}/{page}",
                "current": code == language,
                "available": pagename
                in pages_by_version.get(CURRENT_VERSION, {}).get(code, set()),
            }
            for code, name in sc.LANGUAGES.items()
        ],
        "versions": [
            {
                "slug": slug,
                "url": f"{site_root}{meta['path']}{language}/{page}",
                "current": slug == CURRENT_VERSION,
                "available": pagename
                in pages_by_version.get(slug, {}).get(language, set()),
            }
            for slug, meta in sc.VERSIONS.items()
        ],
        "downloads_available": DOWNLOADS_BUILT,
        "downloads": [
            {
                "label": label,
                "url": f"{site_root}downloads/{CURRENT_VERSION}/{language}/"
                f"{sc.download_basename(language)}.{ext}",
            }
            for ext, label in sc.DOWNLOAD_FORMATS.items()
        ],
        "search_url": f"{lang_root}search.html",
        "github_url": sc.GITHUB_URL,
        "rtd_url": sc.RTD_PROJECT_URL,
        "rtd_active": sc.RTD_ACTIVE,
    }


def _uart_copy_context(app, pagename, templatename, context, doctree):
    if pagename == "04-projects/uart":
        app.add_js_file("js/uart-copy.js", defer="defer")


def make_config(language):
    basename = sc.download_basename(language)

    def setup(app):
        app.connect("html-page-context", _flyout_context)
        app.connect("html-page-context", _uart_copy_context)

    return {
        "setup": setup,
        # -- Project ---------------------------------------------------------
        "project": sc.PROJECT_NAME,
        "author": sc.AUTHOR,
        "copyright": f"{sc.COPYRIGHT_YEAR}, {sc.AUTHOR}",
        "release": CURRENT_VERSION,
        "version": CURRENT_VERSION,
        "language": language,
        # -- General ---------------------------------------------------------
        "extensions": ["myst_parser"],
        "source_suffix": {".rst": "restructuredtext", ".md": "markdown"},
        "root_doc": "index",
        "templates_path": [os.path.join(SHARED_DIR, "_templates")],
        "exclude_patterns": ["_build", ".readthedocs.yaml", *sc.EXCLUDED_SOURCE_FILES],
        # -- HTML ------------------------------------------------------------
        "html_theme": "sphinx_rtd_theme",
        "html_static_path": [os.path.join(SHARED_DIR, "_static")],
        "html_css_files": ["css/custom.css"],
        "html_logo": os.path.join(SHARED_DIR, "_static", "img", "logo.svg"),
        "html_favicon": os.path.join(SHARED_DIR, "_static", "img", "logo.svg"),
        "html_title": sc.PROJECT_NAME,
        "html_show_sourcelink": False,
        "html_copy_source": False,
        "html_theme_options": {
            "navigation_depth": 4,
            "collapse_navigation": True,
            "sticky_navigation": True,
            "prev_next_buttons_location": "bottom",
            "style_external_links": True,
            # On Read the Docs the theme renders the native Addons flyout.
            "flyout_display": "attached" if ON_RTD else "hidden",
        },
        "html_context": {
            "display_github": True,
            "github_user": sc.GITHUB_USER,
            "github_repo": sc.GITHUB_REPO,
            "github_version": "main",
            "conf_py_path": f"/docs/{language}/",
            "ea_strings": UI_STRINGS.get(language, UI_STRINGS["en"]),
        },
        # -- Downloads (PDF / EPUB / HTML ZIP) -------------------------------
        "latex_engine": "pdflatex",
        "latex_documents": [
            ("index", f"{basename}.tex", sc.PROJECT_NAME, sc.AUTHOR, "manual"),
        ],
        "epub_basename": basename,
        "epub_title": sc.PROJECT_NAME,
        "epub_author": sc.AUTHOR,
        "epub_publisher": sc.AUTHOR,
        "epub_copyright": f"{sc.COPYRIGHT_YEAR}, {sc.AUTHOR}",
        "epub_exclude_files": ["search.html"],
    }
