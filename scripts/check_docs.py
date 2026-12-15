#!/usr/bin/env python3
"""Validate local links, file sizes and generated catalog consistency."""

from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LIMIT_BYTES = 314_572_800
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")


class LocalHTMLLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name in {"href", "src"} and value:
                self.links.append(value)


def check_link(source: Path, link: str, errors: list[str]) -> None:
    parsed = urlsplit(link)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return
    target = (source.parent / unquote(parsed.path)).resolve()
    if not target.is_relative_to(ROOT):
        errors.append(f"{source.relative_to(ROOT)}: path escapes repository: {link}")
    elif not target.exists():
        errors.append(f"{source.relative_to(ROOT)}: missing target: {link}")


def main() -> int:
    errors: list[str] = []
    files = [
        path for path in ROOT.rglob("*")
        if not any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts) and path.is_file()
    ]
    too_large = [path for path in files if path.stat().st_size > LIMIT_BYTES]
    if too_large:
        for path in too_large:
            print(f"ERROR: too large; metadata only: {path.relative_to(ROOT)}")
        return 1

    docs_count = 0
    for path in files:
        if path.suffix not in {".md", ".html"}:
            continue
        docs_count += 1
        text = path.read_text(encoding="utf-8-sig")
        if path.suffix == ".md":
            # Example URLs in code fences or inline code are documentation, not actual links.
            prose = re.sub(r"^```[^\n]*\n.*?^```[^\n]*$", "", text, flags=re.M | re.S)
            prose = re.sub(r"`[^`\n]+`", "", prose)
            links = [(match.group(1) or match.group(2)) for match in MARKDOWN_LINK.finditer(prose)]
        else:
            parser = LocalHTMLLinks()
            parser.feed(text)
            links = parser.links
        for link in links:
            check_link(path, link, errors)

    data_path = ROOT / "data" / "fx-cards.json"
    cards = json.loads(data_path.read_text(encoding="utf-8"))
    expected = f"window.GAMEFX_CATALOG = {json.dumps(cards, ensure_ascii=False, separators=(',', ':'))};\n"
    generated_path = ROOT / "web" / "catalog.js"
    if not generated_path.exists() or generated_path.read_bytes() != expected.encode("utf-8"):
        errors.append("web/catalog.js is stale or uses non-LF line endings; run python scripts/build_catalog.py.")
    for card in cards:
        for source in card["sources"]:
            # Card URLs resolve relative to index.html at the repository root.
            check_link(ROOT / "index.html", source["url"], errors)

    snapshot_path = ROOT / "data" / "github-snapshot.json"
    if snapshot_path.exists():
        snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
        if not isinstance(snapshot.get("repositories"), list) or not snapshot["repositories"]:
            errors.append("data/github-snapshot.json: missing non-empty 'repositories' array.")

    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print(f"Checked {docs_count} documents, {len(cards)} cards and {len(files)} files: passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
