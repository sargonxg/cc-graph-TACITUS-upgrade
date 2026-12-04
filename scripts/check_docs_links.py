#!/usr/bin/env python3
"""Smoke-check that Docusaurus tutorial entry points and relative .md links resolve.

No network, Neo4j, or package publish step. Intended for local/CI docs hygiene.

Usage (from repository root):

    python3 scripts/check_docs_links.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "docs"

# High-visibility entry points called out in docs/TOUR.md
REQUIRED = (
    DOCS / "intro.md",
    DOCS / "tutorials" / "first-context-graph-app.md",
    DOCS / "tutorials" / "customizing-domain-ontology.md",
)

LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")


def _resolve_md_link(source: Path, url: str) -> Path | None:
    if url.startswith(("http://", "https://", "mailto:", "#")):
        return None
    path = url.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return None
    if path.startswith("/"):
        # Docusaurus absolute doc paths are site routes, not filesystem paths here.
        return None
    target = (source.parent / path).resolve()
    if target.exists():
        return target
    if not target.suffix:
        md = target.with_suffix(".md")
        if md.exists():
            return md
    return target


def main() -> int:
    missing = [str(p.relative_to(ROOT)) for p in REQUIRED if not p.is_file()]
    if missing:
        print("Missing required tutorial/docs entry points:", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        return 1

    broken: list[tuple[str, str]] = []
    for md in sorted(DOCS.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            url = match.group(2).strip()
            resolved = _resolve_md_link(md, url)
            if resolved is None:
                continue
            if not resolved.exists():
                broken.append((str(md.relative_to(ROOT)), url))

    if broken:
        print("Broken relative markdown links:", file=sys.stderr)
        for path, url in broken:
            print(f"  - {path}: ({url})", file=sys.stderr)
        return 1

    print("docs link smoke check: ok")
    for p in REQUIRED:
        print(f"  ✓ {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
