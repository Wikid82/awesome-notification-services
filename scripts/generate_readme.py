#!/usr/bin/env python3
"""Regenerate service lists in README.md and each docs/<category>/index.md.

Usage:
    python scripts/generate_readme.py          # rewrite files in place
    python scripts/generate_readme.py --check  # exit 1 if anything is out of date
"""
from __future__ import annotations

import argparse
import re
import sys

from common import DOCS, ROOT, categories, read_frontmatter, services

START = "<!-- services:start -->"
END = "<!-- services:end -->"


def replace_block(text: str, body: str, path) -> str:
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise SystemExit(f"{path}: missing {START} / {END} markers")
    return pattern.sub(lambda _: f"{START}\n{body}\n{END}", text, count=1)


def category_title(cat) -> str:
    return read_frontmatter(cat / "index.md").get("title", cat.name)


def entries(cat, prefix: str) -> list[str]:
    items = []
    for svc in services(cat):
        fm = read_frontmatter(svc)
        items.append((fm["title"].lower(), f"- [{fm['title']}]({prefix}{svc.name}) - {fm['description']}"))
    return [line for _, line in sorted(items)]


def build_nav() -> str:
    def q(s: str) -> str:
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

    lines = ["nav = [", '  { "Home" = "index.md" },']
    for cat in categories():
        lines.append(f"  {{ {q(category_title(cat))} = [")
        lines.append(f'    "{cat.name}/index.md",')
        for svc in sorted(services(cat), key=lambda s: read_frontmatter(s)["title"].lower()):
            lines.append(f"    {{ {q(read_frontmatter(svc)['title'])} = \"{cat.name}/{svc.name}\" }},")
        lines.append("  ] },")
    lines.append("]")
    return "\n".join(lines)


def build() -> dict:
    """Return {path: new_text} for every generated file."""
    out = {}
    readme = ROOT / "README.md"
    sections = []
    for cat in categories():
        lines = entries(cat, f"docs/{cat.name}/")
        if not lines:
            continue
        sections.append(f"### [{category_title(cat)}](docs/{cat.name}/index.md)\n\n" + "\n".join(lines))
    out[readme] = replace_block(readme.read_text(encoding="utf-8"), "\n\n".join(sections), readme)
    for cat in categories():
        idx = cat / "index.md"
        out[idx] = replace_block(idx.read_text(encoding="utf-8"), "\n".join(entries(cat, "")), idx)
    toml = ROOT / "zensical.toml"
    pat = re.compile(r"(# nav:start\n).*?(\n# nav:end)", re.S)
    old = toml.read_text(encoding="utf-8")
    if not pat.search(old):
        raise SystemExit(f"{toml}: missing nav markers")
    out[toml] = pat.sub(lambda m: m.group(1) + build_nav() + m.group(2), old, count=1)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="fail if generated content is stale")
    args = ap.parse_args()
    stale = []
    for path, text in build().items():
        if path.read_text(encoding="utf-8") != text:
            stale.append(path.relative_to(ROOT))
            if not args.check:
                path.write_text(text, encoding="utf-8")
    if args.check and stale:
        print("Out of date (run `python scripts/generate_readme.py`):", file=sys.stderr)
        for p in stale:
            print(f"  {p}", file=sys.stderr)
        return 1
    print("Up to date." if args.check else f"Updated {len(stale)} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
