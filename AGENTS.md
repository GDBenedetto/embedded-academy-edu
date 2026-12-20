# Agent Instructions

These rules apply automatically to every task in this repository.

## Documentation content

When writing or reviewing documentation pages:

- Write educational, professional, concise and direct content.
- Use carefully selected examples with brief, relevant comments.
- Check every statement for technical accuracy and relevance to the topic.
- Use correct and consistent technical terminology throughout a page.
- Revise or remove ambiguous or unclear content. Prioritize accuracy and
  clarity over completeness: less content that is explained correctly is
  better than more content that is unclear or potentially misleading.

## Conventions

- See [docs/structure.md](docs/structure.md) for page layout and writing
  conventions.
- Validate changes with `.venv/bin/python tools/check_structure.py` and
  `.venv/bin/sphinx-build -W -E -b html docs/<lang> <outdir>`.
