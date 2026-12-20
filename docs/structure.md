# Documentation Structure

The documentation uses three matching Sphinx source trees for English,
German and Italian. Only categories with written documentation are currently
included:

```text
docs/
├── shared/
│   ├── conf_common.py
│   ├── site_config.py
│   ├── _templates/
│   └── _static/
├── en/
│   ├── conf.py
│   ├── index.rst
│   ├── 01-development-tools-and-workflow/
│   │   ├── index.rst
│   │   └── git-and-version-control.rst
│   ├── 02-programming-fundamentals/
│   │   ├── index.rst
│   │   ├── c-fundamentals.rst
│   │   ├── cpp-fundamentals.rst
│   │   ├── loops.rst
│   │   ├── operators-and-conditions.rst
│   │   └── variables-and-data-types.rst
│   ├── 03-wireless-communication/
│   │   ├── index.rst
│   │   ├── 433-mhz-rf-transmitter-and-receiver.rst
│   │   └── csv-control-messages.rst
│   └── 04-projects/
│       ├── index.rst
│       └── uart.rst
├── de/  Same documentation page paths, with German content
├── it/  Same documentation page paths, with Italian content
└── requirements.txt

tools/
├── build_site.py
└── check_structure.py
```

The German `git-and-version-control.rst`,
`433-mhz-rf-transmitter-and-receiver.rst` and `csv-control-messages.rst` pages
have content; their English and Italian counterparts are retained as title-only
placeholders to keep page paths aligned for the language selector. Category
index pages are kept only when their toctree contains documentation pages.

## Writing pages

Read the Docs runs the builder configured in `.readthedocs.yaml` (Sphinx), so
file and markup rules follow Sphinx and the conventions below.

| Aspect | Rule |
|---|---|
| File type | reStructuredText (`.rst`). MyST Markdown is enabled but not used for pages. |
| File name | Lowercase kebab-case slug, ASCII only, no spaces: `operators-and-conditions.rst` |
| Location | `docs/<language>/<NN-category>/<slug>.rst`; identical path in `en/`, `de/` and `it/` |
| Registration | Add the slug (without `.rst`) to the parent `index.rst` toctree. Unlisted pages cause a warning, which fails the build. |
| Encoding | UTF-8, LF line endings, spaces only, 3-space indentation inside directives |
| Title | One page title per file; underline length equals the title length |
| Heading levels | `=` page title, `-` section, `~` subsection, `^` sub-subsection |
| Labels | Page label above the title: `.. _<prefix>-<slug>:` (for example `pf-loops`) |
| Cross-references | `` :doc:`loops` `` for pages, `` :ref:`pf-loops` `` for labels |
| Code | `.. code-block:: c` or `cpp`, optional `:caption:` |
| Callouts | `.. note::`, `.. tip::`, `.. warning::` |
| Images | Page-specific `images/` folder next to the page; `.. figure::` with `:alt:` |

Teaching pages use the following section order:

```rst
.. _pf-loops:

Loops
=====

.. rubric:: Learning objectives

- ...

Overview
--------

Concepts
--------

Subtopic
~~~~~~~~

Examples
--------

Common pitfalls
---------------

Exercises
---------

Summary
-------

See also
--------

- :doc:`variables-and-data-types`
```

`docs/en/02-programming-fundamentals/loops.rst` is a complete example.

Project pages prioritize source code: use a short title, a `src/` tree and
file paths as headings. Keep source files under `projects/<project>/src/`
and use `literalinclude` to show the same files in all languages.

## Shared images and other assets

Create `docs/shared/_static/images/` when adding the first shared image.
The common Sphinx configuration copies the contents of `docs/shared/_static/`
into `_static/` in each language build.

This shared static directory is suitable for site-wide assets and files
referenced by templates or styles. When adding an illustration with the RST
`.. image::` directive, Sphinx expects the image source to be inside that
language's documentation source tree. Put such a source image next to its page
or in a nearby page-specific `images/` directory in each language tree. The
language-parity check compares documentation page paths, not image files.

## Shared configuration

- `docs/shared/site_config.py` defines project metadata, languages, versions
  and download formats.
- `docs/shared/conf_common.py` provides the common Sphinx configuration.
- `docs/shared/_templates/` contains the shared theme layout and the
  GitHub-Pages flyout template.
- `docs/shared/_static/` contains the shared CSS, logo and static assets.
- Each `docs/<language>/conf.py` selects the language and imports the common
  configuration.
- The root `.readthedocs.yaml` configures the English project;
  `docs/de/.readthedocs.yaml` and `docs/it/.readthedocs.yaml` configure its
  German and Italian translation projects.
- `.github/workflows/docs.yml` builds and deploys the GitHub Pages site.
- `tools/build_site.py` builds all configured languages and versions, plus
  PDF, EPUB and HTML ZIP downloads.
- `tools/check_structure.py` verifies that the language trees have the same
  documentation page paths.
