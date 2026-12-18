# Documentation Structure

The documentation is organized as three matching Sphinx source trees. The
English tree is shown below; `docs/de/` and `docs/it/` use the same paths and
toctree hierarchy, with localized page titles.

```text
docs/
├── shared/
│   ├── conf_common.py
│   ├── site_config.py
│   ├── _templates/
│   │   ├── layout.html
│   │   └── versions.html
│   └── _static/
│       ├── css/
│       │   └── custom.css
│       ├── img/
│       │   └── logo.svg
│       └── images/                Shared static images for all languages
│           └── .gitkeep
├── en/                             Same structure as docs/de/ and docs/it/
│   ├── conf.py
│   ├── index.rst
│   ├── 01-development-tools-and-workflow/
│   │   ├── index.rst
│   │   └── development-environment, visual-studio-code, arduino-ide,
│   │       platformio, git-and-version-control, github, build-systems,
│   │       debugging, testing, documentation-tools
│   ├── 02-programming-fundamentals/
│   │   ├── index.rst
│   │   └── c-fundamentals, cpp-fundamentals, variables-and-data-types,
│   │       operators-and-conditions, loops, functions, arrays-and-strings,
│   │       pointers-and-references, data-structures,
│   │       object-oriented-programming
│   ├── 03-embedded-systems-fundamentals/
│   │   ├── index.rst
│   │   └── introduction, system-architecture,
│   │       microcontrollers-and-microprocessors,
│   │       microcontroller-architecture, memory-and-registers,
│   │       digital-and-analog-signals, gpio-fundamentals,
│   │       electronics-fundamentals
│   ├── 04-microcontroller-programming/
│   │   ├── index.rst
│   │   └── microcontroller-program-structure, digital-input-and-output,
│   │       analog-input-and-output, analog-to-digital-conversion,
│   │       pulse-width-modulation, interrupts, timers-and-counters,
│   │       serial-communication, embedded-c-cpp-programming,
│   │       sensors-and-actuators, motors-and-servos, lcd-displays
│   ├── 05-microcontroller-platforms/
│   │   ├── index.rst
│   │   ├── arduino/
│   │   │   ├── index.rst
│   │   │   └── introduction, hardware, sketch-structure-setup-loop,
│   │   │       core-functions, digital-and-analog-io,
│   │   │       serial-communication, library-management
│   │   ├── esp32/
│   │   │   ├── index.rst
│   │   │   └── introduction, hardware, gpio-and-adc, pwm,
│   │   │       wifi-configuration, bluetooth, mqtt-integration
│   │   └── raspberry-pi-pico/
│   │       ├── index.rst
│   │       └── introduction, hardware, gpio-and-adc, pwm,
│   │           sdk-and-toolchain
│   ├── 06-communication-interfaces-and-protocols/
│   │   ├── index.rst
│   │   ├── wired-interfaces/
│   │   │   ├── index.rst
│   │   │   └── uart, i2c, spi, can-bus, rs-232
│   │   ├── wireless-communication/
│   │   │   ├── index.rst
│   │   │   └── bluetooth, wi-fi
│   │   └── networking-and-messaging/
│   │       ├── index.rst
│   │       └── tcp-ip, http, mqtt
│   ├── 07-advanced-embedded-systems/
│   │   └── index.rst, real-time-systems, rtos, multitasking,
│   │       task-scheduling, memory-management, system-integration,
│   │       iot-architectures
│   └── 08-projects-and-practical-applications/
│       └── index.rst, beginner-projects, intermediate-projects,
│           advanced-projects, arduino-exercises, esp32-projects,
│           esp32-iot-applications, iot-projects, laboratory-exercises,
│           practical-assignments, integrated-systems
├── de/                             German translations; same page paths
├── it/                             Italian translations; same page paths
└── requirements.txt

tools/
├── build_site.py                   Builds languages, versions and downloads
└── check_structure.py              Checks page-path parity across languages
```

The topic names in the tree are page slugs; each is an `.rst` file. Category
and platform `index.rst` files hold hidden toctrees. Pages that are not yet
written contain only their titles.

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

Every leaf page uses the same section order:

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

## Shared images and other assets

Use `docs/shared/_static/images/` for image files shared by the English,
German and Italian documentation projects. The common Sphinx configuration
copies this directory into each build at `_static/images/`. The folder is
tracked with a `.gitkeep` file until actual assets are added.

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
