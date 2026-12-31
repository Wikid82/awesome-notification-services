#!/usr/bin/env python3
"""Validate frontmatter and structure of every service page in docs/."""
from __future__ import annotations

import re
import sys

from common import ROOT, categories, read_frontmatter, services

REQUIRED = ["title", "description", "url", "docs_url", "hosting", "auth", "license", "tags"]
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.md$")
SECTIONS = ["## Key features", "## Authentication and integration", "## Links"]
HOSTING = {"self-hosted", "hybrid", "hosted", "library", "protocol"}


def check_hosting(value) -> str | None:
    allowed = ", ".join(sorted(HOSTING))
    if isinstance(value, str):
        if value not in HOSTING:
            return f"hosting must be one of {allowed}"
        return None
    if isinstance(value, list):
        if not value or not all(isinstance(v, str) and v in HOSTING for v in value):
            return f"hosting values must be from {allowed}"
        if len(value) != len(set(value)):
            return "hosting list must not contain duplicate values"
        if len(value) == 1:
            return "use a single string instead of a one-item list for hosting"
        if len(value) > 2 or "library" not in value:
            return "hosting may only have two values when one of them is 'library'"
        return None
    return f"hosting must be one of {allowed}, or a two-item list including 'library'"


def check(path) -> list[str]:
    rel = path.relative_to(ROOT)
    errs = []
    if not SLUG.match(path.name):
        errs.append(f"{rel}: filename must be a lowercase hyphenated slug")
    try:
        fm = read_frontmatter(path)
    except Exception as exc:  # noqa: BLE001
        return errs + [str(exc)]
    for key in REQUIRED:
        if key not in fm or fm[key] in (None, "", []):
            errs.append(f"{rel}: missing required field '{key}'")
    desc = fm.get("description")
    if isinstance(desc, str):
        if len(desc) >= 100:
            errs.append(f"{rel}: description must be under 100 characters ({len(desc)})")
        if not desc.endswith("."):
            errs.append(f"{rel}: description must end with a period")
    for key in ("url", "docs_url"):
        if isinstance(fm.get(key), str) and not fm[key].startswith("https://"):
            errs.append(f"{rel}: {key} must be an https:// URL")
    if "hosting" in fm and fm["hosting"] not in (None, "", []):
        err = check_hosting(fm["hosting"])
        if err:
            errs.append(f"{rel}: {err}")
    tags = fm.get("tags")
    if tags is not None and not (isinstance(tags, list) and all(isinstance(t, str) for t in tags)):
        errs.append(f"{rel}: tags must be a list of strings")
    body = path.read_text(encoding="utf-8")
    for heading in SECTIONS:
        if heading not in body:
            errs.append(f"{rel}: missing section '{heading}'")
    return errs


def main() -> int:
    errs, count = [], 0
    for cat in categories():
        for svc in services(cat):
            count += 1
            errs += check(svc)
    for e in errs:
        print(e, file=sys.stderr)
    print(f"Checked {count} service page(s): {len(errs)} problem(s).")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
