#!/usr/bin/env python3
"""Build the complete static site (all languages x all versions) for GitHub Pages.

Output layout (``_site/`` by default)::

    index.html                    -> redirects to en/
    404.html
    en/ de/ it/                   -> "latest" version
    stable/en/ stable/de/ ...     -> "stable" version
    downloads/<version>/<lang>/embedded-academy-<lang>.{pdf,epub,zip}

"latest" is built from the current checkout. "stable" is built from the newest
``v*`` git tag; if no tag exists it is built from the current checkout as well.

This script is only needed for static hosting. Read the Docs builds each
language project on its own and does not use it.
"""

import argparse
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "docs" / "shared"))

import site_config as sc  # noqa: E402


def run(cmd, **kwargs):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, check=True, **kwargs)


def newest_version_tag():
    result = subprocess.run(
        ["git", "tag", "--list", "v*", "--sort=-v:refname"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    tags = result.stdout.split()
    return tags[0] if tags else None


def sphinx(
    builder,
    src,
    out,
    doctrees,
    version,
    downloads,
    available_pages,
    make_mode=False,
):
    env = dict(
        os.environ,
        EA_VERSION=version,
        EA_DOWNLOADS="1" if downloads else "0",
        EA_FULL_SITE="1",
        EA_AVAILABLE_PAGES=json.dumps(available_pages),
    )
    if make_mode:
        cmd = [sys.executable, "-m", "sphinx", "-M", builder, src, out]
    else:
        cmd = [sys.executable, "-m", "sphinx", "-b", builder, src, out]
    cmd += ["-d", doctrees, "-W", "--keep-going", "-q"]
    run(cmd, env=env)


def zip_dir(directory, zip_path, prefix):
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(directory.rglob("*")):
            if file.is_file():
                zf.write(file, Path(prefix) / file.relative_to(directory))


def source_docnames(source_root, lang):
    source_dir = source_root / "docs" / lang
    if not source_dir.is_dir():
        return []
    return sorted(
        path.relative_to(source_dir).with_suffix("").as_posix()
        for path in source_dir.rglob("*")
        if path.suffix in {".rst", ".md"} and path.name not in sc.EXCLUDED_SOURCE_FILES
    )


def build_language(
    source_root, version, lang, site_dir, work_dir, downloads, available_pages
):
    src = source_root / "docs" / lang
    if not (src / "conf.py").exists():
        if version == sc.DEFAULT_VERSION:
            raise FileNotFoundError(f"{version}/{lang}: missing {src}/conf.py")
        print(f"! {version}/{lang}: no docs/{lang} in this source, skipped")
        return
    html_out = site_dir / sc.VERSIONS[version]["path"] / lang
    doctrees = work_dir / "doctrees" / version / lang
    sphinx("html", src, html_out, doctrees, version, downloads, available_pages)

    if not downloads:
        return
    basename = sc.download_basename(lang)
    dl_dir = site_dir / "downloads" / version / lang
    dl_dir.mkdir(parents=True, exist_ok=True)

    epub_out = work_dir / "epub" / version / lang
    sphinx("epub", src, epub_out, doctrees, version, downloads, available_pages)
    shutil.copy2(epub_out / f"{basename}.epub", dl_dir / f"{basename}.epub")

    latex_out = work_dir / "latex" / version / lang
    sphinx(
        "latexpdf",
        src,
        latex_out,
        doctrees,
        version,
        downloads,
        available_pages,
        make_mode=True,
    )
    shutil.copy2(latex_out / "latex" / f"{basename}.pdf", dl_dir / f"{basename}.pdf")

    zip_dir(html_out, dl_dir / f"{basename}.zip", basename)


def redirect_page(target):
    target = html.escape(target, quote=True)
    return (
        "<!DOCTYPE html>\n<html><head><meta charset=\"utf-8\">\n"
        f"<meta http-equiv=\"refresh\" content=\"0; url={target}\">\n"
        f"<link rel=\"canonical\" href=\"{target}\">\n"
        f"<title>{html.escape(sc.PROJECT_NAME)}</title></head>\n"
        f"<body><p><a href=\"{target}\">{html.escape(sc.PROJECT_NAME)}</a></p></body></html>\n"
    )


def not_found_page(base_path):
    links = "\n".join(
        f'      <li><a href="{base_path}{code}/">{html.escape(name)}</a></li>'
        for code, name in sc.LANGUAGES.items()
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>404 &mdash; {html.escape(sc.PROJECT_NAME)}</title>
  <style>
    body {{ font-family: Lato, "Helvetica Neue", Arial, sans-serif; color: #404040;
           background: #edf0f2; margin: 0; }}
    main {{ max-width: 640px; margin: 10vh auto; background: #fcfcfc; padding: 2rem 2.5rem;
           box-shadow: 0 1px 3px rgba(0,0,0,.1); }}
    h1 {{ font-family: "Roboto Slab", Georgia, serif; font-weight: 700; margin-top: 0; }}
    a {{ color: #2980b9; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <main>
    <h1>404</h1>
    <p>The requested page does not exist in this language or version.</p>
    <ul>
{links}
    </ul>
  </main>
</body>
</html>
"""


def write_root_files(site_dir, base_path):
    default = sc.DEFAULT_LANGUAGE
    (site_dir / "index.html").write_text(redirect_page(f"{default}/"), encoding="utf-8")
    for version, meta in sc.VERSIONS.items():
        if meta["path"] and (site_dir / meta["path"]).is_dir():
            (site_dir / meta["path"] / "index.html").write_text(
                redirect_page(f"{default}/"), encoding="utf-8"
            )
    (site_dir / "404.html").write_text(not_found_page(base_path), encoding="utf-8")
    (site_dir / ".nojekyll").write_text("", encoding="utf-8")
    (site_dir / ".embedded-academy-site").write_text(
        "Generated by tools/build_site.py\n", encoding="utf-8"
    )


def prepare_output_directory(site_dir):
    repo_output = REPO_ROOT / "_site"
    if site_dir == REPO_ROOT or site_dir in REPO_ROOT.parents:
        raise ValueError(f"Refusing to use a protected output path: {site_dir}")
    if REPO_ROOT in site_dir.parents and site_dir != repo_output:
        raise ValueError(
            f"Output inside the repository is restricted to {repo_output}: {site_dir}"
        )
    if site_dir.is_symlink():
        raise ValueError(f"Refusing to replace a symlink output path: {site_dir}")
    if site_dir.exists():
        if not site_dir.is_dir():
            raise ValueError(f"Output path is not a directory: {site_dir}")
        is_current_site = (
            site_dir == repo_output
            and (site_dir / ".nojekyll").is_file()
            and (site_dir / "index.html").is_file()
            and (site_dir / "404.html").is_file()
        )
        is_marked_site = (site_dir / ".embedded-academy-site").is_file()
        if not (is_current_site or is_marked_site) and any(site_dir.iterdir()):
            raise ValueError(
                f"Refusing to remove an existing directory not generated by this tool: {site_dir}"
            )
        if is_current_site or is_marked_site:
            shutil.rmtree(site_dir)
    site_dir.mkdir(parents=True, exist_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--output", default=str(REPO_ROOT / "_site"), help="output directory")
    parser.add_argument(
        "--versions", nargs="+", default=list(sc.VERSIONS), choices=list(sc.VERSIONS)
    )
    parser.add_argument(
        "--languages", nargs="+", default=list(sc.LANGUAGES), choices=list(sc.LANGUAGES)
    )
    parser.add_argument(
        "--no-downloads", action="store_true", help="skip PDF/EPUB/HTML ZIP (faster)"
    )
    parser.add_argument(
        "--stable-ref",
        default="auto",
        help="git ref for 'stable' (default: newest v* tag, else current checkout)",
    )
    parser.add_argument(
        "--base-path",
        default="/",
        help="URL path the site is served from, used by 404.html (e.g. /embedded-academy-edu/)",
    )
    args = parser.parse_args()

    base_path = "/" + args.base_path.strip("/") + "/" if args.base_path.strip("/") else "/"
    site_dir = Path(args.output).resolve()
    downloads = not args.no_downloads
    prepare_output_directory(site_dir)

    with tempfile.TemporaryDirectory(prefix="ea-build-") as tmp:
        work_dir = Path(tmp)
        sources = {}
        worktrees = []
        for version in args.versions:
            source_root = REPO_ROOT
            if version == "stable":
                ref = newest_version_tag() if args.stable_ref == "auto" else args.stable_ref
                if ref:
                    worktree = work_dir / "stable-src"
                    run(["git", "worktree", "add", "--detach", str(worktree), ref], cwd=REPO_ROOT)
                    source_root = worktree
                    worktrees.append(worktree)
                    print(f"* stable -> {ref}")
                else:
                    print("* stable -> current checkout (no v* tag found)")
            sources[version] = source_root

        available_pages = {
            version: {
                lang: source_docnames(source_root, lang)
                for lang in args.languages
            }
            for version, source_root in sources.items()
        }
        try:
            for version, source_root in sources.items():
                for lang in args.languages:
                    build_language(
                        source_root,
                        version,
                        lang,
                        site_dir,
                        work_dir,
                        downloads,
                        available_pages,
                    )
        finally:
            for worktree in worktrees:
                run(
                    ["git", "worktree", "remove", "--force", str(worktree)],
                    cwd=REPO_ROOT,
                )

    write_root_files(site_dir, base_path)
    print(f"Site written to {site_dir}")


if __name__ == "__main__":
    main()
