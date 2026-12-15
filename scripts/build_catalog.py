#!/usr/bin/env python3
"""Build the standalone GameFX Atlas catalog from its editable JSON source."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "fx-cards.json"
OUTPUT = ROOT / "web" / "catalog.js"
REQUIRED_FIELDS = {
    "id",
    "title",
    "englishTitle",
    "category",
    "event",
    "techniques",
    "engines",
    "complexity",
    "visual",
    "accent",
    "summary",
    "recipe",
    "parameters",
    "pitfalls",
    "acceptance",
    "prompt",
    "sources",
    "status",
}


def main() -> None:
    if SOURCE.stat().st_size > 314_572_800:
        raise SystemExit("Catalog exceeds 300 MiB; only file metadata was inspected.")
    cards = json.loads(SOURCE.read_text(encoding="utf-8"))
    if not isinstance(cards, list) or not cards:
        raise SystemExit("Expected a non-empty JSON array of cards.")

    ids: set[str] = set()
    for index, card in enumerate(cards, start=1):
        missing = REQUIRED_FIELDS - card.keys()
        if missing:
            raise SystemExit(f"Card {index} is missing fields: {', '.join(sorted(missing))}")
        if card["id"] in ids:
            raise SystemExit(f"Duplicate card ID: {card['id']}")
        ids.add(card["id"])
        if not isinstance(card["complexity"], int) or not 1 <= card["complexity"] <= 3:
            raise SystemExit(f"{card['id']}: complexity must be an integer from 1 to 3.")
        if not card["sources"]:
            raise SystemExit(f"{card['id']}: at least one source or related standard is required.")

    payload = json.dumps(cards, ensure_ascii=False, separators=(",", ":"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(f"window.GAMEFX_CATALOG = {payload};\n", encoding="utf-8")
    print(f"Built {len(cards)} cards -> {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
