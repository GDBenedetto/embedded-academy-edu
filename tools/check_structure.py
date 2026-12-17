#!/usr/bin/env python3
"""Check that every language tree has exactly the same set of pages.

Identical page paths are what allow the language selector to switch to the
corresponding page. Exits with status 1 and lists the differences otherwise.
"""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS = REPO_ROOT / "docs"
sys.path.insert(0, str(DOCS / "shared"))

import site_config as sc  # noqa: E402

SOURCE_SUFFIXES = {".rst", ".md"}


def pages(lang_dir):
    return {
        p.relative_to(lang_dir).with_suffix("").as_posix()
        for p in lang_dir.rglob("*")
        if p.suffix in SOURCE_SUFFIXES
        and p.name not in sc.EXCLUDED_SOURCE_FILES
        and "_build" not in p.parts
    }


def main():
    errors = []
    trees = {}
    for lang in sc.LANGUAGES:
        lang_dir = DOCS / lang
        if not (lang_dir / "conf.py").is_file():
            errors.append(f"docs/{lang}/conf.py is missing")
            continue
        trees[lang] = pages(lang_dir)

    reference_lang = sc.DEFAULT_LANGUAGE
    reference = trees.get(reference_lang, set())
    for lang, docs in trees.items():
        if lang == reference_lang:
            continue
        for doc in sorted(reference - docs):
            errors.append(f"docs/{lang}: missing page '{doc}' (exists in {reference_lang})")
        for doc in sorted(docs - reference):
            errors.append(f"docs/{lang}: extra page '{doc}' (missing in {reference_lang})")

    if errors:
        print("Language trees are not in sync:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: {len(reference)} pages in each of {', '.join(trees)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
