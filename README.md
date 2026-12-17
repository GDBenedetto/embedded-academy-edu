# Embedded Academy

Multilingual technical documentation platform for education: embedded systems, Arduino, ESP32, C/C++, electronics, communication protocols, IoT/MQTT and practical projects.

Built with [Sphinx](https://www.sphinx-doc.org/) and the official [Read the Docs theme](https://sphinx-rtd-theme.readthedocs.io/). Hosted on **GitHub Pages** for now, and ready to move to **Read the Docs Community**.

| Language | Latest | Stable |
|----------|--------|--------|
| English  | `/en/` | `/stable/en/` |
| Deutsch  | `/de/` | `/stable/de/` |
| Italiano | `/it/` | `/stable/it/` |

Published site: <https://gdbenedetto.github.io/embedded-academy-edu/>

> **Status: Phase 1 (structure only).** All pages exist, but each one contains only its title. Educational content is added in Phase 2.

---

## Repository structure

```
.github/workflows/docs.yml   GitHub Actions: check, build and deploy to GitHub Pages
.readthedocs.yaml            Read the Docs config for the English (main) project
Makefile                     Shortcuts for local builds
docs/
  requirements.txt           Pinned build dependencies (CI and Read the Docs)
  shared/                    Shared by all languages
    site_config.py           Project metadata, languages, versions, download formats
    conf_common.py           Shared Sphinx configuration (make_config)
    _templates/layout.html   Theme extension: right-hand "On this page" TOC
    _templates/versions.html Flyout menu for GitHub Pages (versions, languages, downloads, search)
    _static/css/custom.css   Styles for the right TOC and the flyout
    _static/img/logo.svg     Logo and favicon
  en/ de/ it/                One Sphinx project per language, same file tree
    conf.py                  Calls make_config("<lang>")
    index.rst                Home page (root toctree)
    01-development-tools-and-workflow/
    02-programming-fundamentals/
    03-embedded-systems-fundamentals/
    04-microcontroller-programming/
    05-microcontroller-platforms/
      arduino/ esp32/ raspberry-pi-pico/
    06-communication-interfaces-and-protocols/
      wired-interfaces/ wireless-communication/ networking-and-messaging/
    07-advanced-embedded-systems/
    08-projects-and-practical-applications/
  de/.readthedocs.yaml       Read the Docs config for the German translation project
  it/.readthedocs.yaml       Read the Docs config for the Italian translation project
tools/
  build_site.py              Builds the full static site into _site/
  check_structure.py         Fails if the language trees have different page sets
```

### Conventions

* **File and folder names are English and identical in every language.** Only the page titles are translated. Identical paths are what let the language selector open the same page in another language. `tools/check_structure.py` enforces this.
* reStructuredText (`.rst`) is the main format. Markdown (`.md`) is supported through MyST Parser.
* Category and platform `index.rst` files use `:hidden:` toctrees, so the sidebar, breadcrumbs and previous/next buttons provide the navigation.
* The hierarchy is an empty content skeleton. Every leaf page contains only its title; adding technical explanations or examples is reserved for the separately approved content phase.

### Learning progression

The eight top-level sections are ordered for a beginner's route:

1. **Development Tools and Workflow** — environment, IDEs, Git/GitHub, build systems, debugging, testing and documentation tools. Version control appears early because it applies throughout the course.
2. **Programming Fundamentals** — C/C++, types, operators, control flow, functions, arrays/strings, pointers/references, data structures and object-oriented programming.
3. **Embedded Systems Fundamentals** — architecture, processors, memory/registers, signals, electronics and conceptual GPIO.
4. **Microcontroller Programming** — generic program structure, I/O, ADC, PWM, interrupts/timers, embedded C/C++, sensors, actuators and displays. Arduino's `setup()`/`loop()` is kept platform-specific.
5. **Microcontroller Platforms** — separate Arduino, ESP32 and Raspberry Pi Pico subtrees for hardware, APIs, frameworks and platform integrations.
6. **Communication Interfaces and Protocols** — wired interfaces, wireless communication, networking and messaging. Core protocol pages are kept separate from platform integrations.
7. **Advanced Embedded Systems** — real-time systems, RTOS, multitasking/scheduling, memory management, system integration and IoT architecture.
8. **Projects and Practical Applications** — levelled projects, IoT, lab exercises, assignments and integrated systems.

The generic “other microcontroller platforms” topic is omitted because it has no defined platform scope; concrete platforms can be added as subtrees. Generic communication topics are not repeated under Arduino or ESP32.

---

## Architecture

### Multilingual
Each language is a separate Sphinx project in `docs/<lang>/`. This matches how Read the Docs handles translations: one project per language, linked as translations. All settings, templates and assets come from `docs/shared/`, so the languages look and behave the same.

### Flyout menu (bottom right)
* **GitHub Pages.** `docs/shared/_templates/versions.html` renders a flyout with the same markup and CSS classes as the native Read the Docs flyout (`.rst-versions`). The theme's existing JavaScript opens and closes it, so there is no custom JavaScript. Every link is relative and computed at build time:
  * **Languages:** the same page in another language.
  * **Versions:** the same page in `latest` or `stable`.
  * **Downloads:** PDF, EPUB and HTML ZIP for the current language and version.
  * **Project links:** GitHub, plus Read the Docs marked as *planned* until `RTD_ACTIVE = True` is set in `site_config.py`.
  * **Search:** submits to the built-in Sphinx search.

  If the downloads were not built (local `make html`), they are shown greyed out and labelled unavailable. If a page doesn't exist in the target version, the site's `404.html` links back to each language's home page.
* **Read the Docs.** When the `READTHEDOCS` environment variable is set, the custom flyout is not rendered. The theme shows the native Read the Docs Addons flyout instead (`flyout_display: attached`).

### Search
Each language and version has its own Sphinx full-text search index: `search.html` plus `searchindex.js`. It works on any static host. On Read the Docs, its server-side search takes over automatically.

### Versions
| Version | GitHub Pages source | Path |
|---------|---------------------|------|
| latest  | `main` branch | `/<lang>/` |
| stable  | newest `v*` git tag (falls back to `main` if no tag exists) | `/stable/<lang>/` |

To add a version, add an entry to `VERSIONS` in `docs/shared/site_config.py` and extend the version handling in `tools/build_site.py`.

---

## Local development

Requirements: Python ≥ 3.13. For PDF downloads you also need a LaTeX distribution with `latexmk`, for example TeX Live or MacTeX.

```bash
python3 -m venv .venv
source .venv/bin/activate
make install                  # pip install -r docs/requirements.txt

make check                    # verify that all language trees match
make html DOCS_LANG=de        # quick build of one language -> _build/de/index.html
make site-fast                # full site without downloads -> _site/
make site                     # full site including PDF/EPUB/HTML ZIP -> _site/
make serve                    # http://localhost:8000/
```

Use `make site` or `make site-fast` to test the flyout. Language and version links only resolve inside the full `_site/` layout.

---

## Deployment: GitHub Pages

The `.github/workflows/docs.yml` workflow runs on:

* **push to `main`:** check, build and deploy
* **push of a `v*` tag:** rebuild and deploy, so `stable` points to the new tag; `latest` is still built from `main`
* **pull requests:** check and build only, no deploy
* **manual run** (`workflow_dispatch`)

Steps: install LaTeX → install Python dependencies → `tools/check_structure.py` → `tools/build_site.py` (warnings are treated as errors) → upload `_site/` → deploy.

### One-time repository setup
1. **Settings → Pages → Build and deployment → Source:** select **GitHub Actions**.
2. To deploy when a `v*` tag is pushed: **Settings → Environments → github-pages → Deployment branches and tags**, then add a tag rule `v*`. Without this rule, GitHub rejects deployments from tags. The next push to `main`, or a manual run on `main`, also updates `stable`.

### Publishing a stable release
```bash
git tag v1.0.0
git push origin v1.0.0
```

---

## Moving to Read the Docs Community

The documentation sources contain nothing specific to GitHub Pages. To move:

1. On <https://app.readthedocs.org/> import the repository as project **`embedded-academy-edu`**, language **English**. It uses `.readthedocs.yaml` at the repository root.
2. Import the repository two more times:
   * **`embedded-academy-edu-de`**: language **German**. Under *Settings → Advanced settings → Path for .readthedocs.yaml*, enter `docs/de/.readthedocs.yaml`.
   * **`embedded-academy-edu-it`**: language **Italian**, config path `docs/it/.readthedocs.yaml`.
3. In the English project, go to *Settings → Translations* and add both translation projects. The native flyout then lists en, de and it.
4. In each project, activate the `latest` and `stable` versions. Read the Docs maps `stable` to the highest version tag automatically.
5. PDF, EPUB and HTML ZIP are built by Read the Docs (`formats` in the config files).
6. In `docs/shared/site_config.py`, set `RTD_ACTIVE = True`. Optionally, remove `.github/workflows/docs.yml` and `tools/build_site.py` if GitHub Pages is no longer needed.

---

## Extending the documentation

### Add a page
1. Create the file at the same path in **every** language, for example `docs/en/05-microcontroller-platforms/arduino/new-topic.rst`, with matching German and Italian paths and translated titles.
2. Add the page to the closest category/platform `index.rst` toctree in each language.
3. Run `make check`.

### Add a chapter
Create a new numbered top-level category folder in all three language trees, with an `index.rst` containing its title and a hidden toctree. Add that category's `index` to each language root toctree. For nested content, create matching subsection folders and indexes in all languages.

### Add a language
1. Copy an existing tree, for example `cp -R docs/en docs/fr`. Set `make_config("fr")` in `docs/fr/conf.py` and translate the titles.
2. Add `"fr": "Français"` to `LANGUAGES` in `docs/shared/site_config.py`, and a `"fr"` entry to `UI_STRINGS` in `docs/shared/conf_common.py`.
3. For Read the Docs, add `docs/fr/.readthedocs.yaml` and a matching translation project.
4. Install the LaTeX language package in the workflow if one is needed (for example `texlive-lang-french`).

---

## License
[MIT](LICENSE)
