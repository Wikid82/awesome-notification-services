"""Shared helpers for reading service pages from docs/."""
from __future__ import annotations

import pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def read_frontmatter(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    data = yaml.safe_load(text[4:end])
    if not isinstance(data, dict):
        raise ValueError(f"{path}: frontmatter must be a mapping")
    return data


def categories() -> list[pathlib.Path]:
    return sorted(p for p in DOCS.iterdir() if p.is_dir() and (p / "index.md").exists())


def services(category: pathlib.Path) -> list[pathlib.Path]:
    return sorted(
        (p for p in category.glob("*.md") if p.name != "index.md"),
        key=lambda p: p.name,
    )
