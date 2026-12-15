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


VALID_VISUALS = {
    "arc",
    "burst",
    "charge",
    "lightning",
    "pickup",
    "projectile",
    "puff",
    "ring",
    "shield",
    "trail",
    "ultimate",
}
VALID_ACCENTS = {
    "blue",
    "coral",
    "cyan",
    "gold",
    "green",
    "orange",
    "red",
    "sand",
    "violet",
}
NON_EMPTY_STR_FIELDS = ("id", "title", "englishTitle", "category", "event", "summary", "prompt", "status")
NON_EMPTY_LIST_FIELDS = ("techniques", "engines", "recipe", "parameters", "pitfalls", "acceptance")


def validate_cards(cards: object) -> list[dict]:
    if not isinstance(cards, list) or not cards:
        raise SystemExit("Expected a non-empty JSON array of cards.")

    ids: set[str] = set()
    for index, card in enumerate(cards, start=1):
        if not isinstance(card, dict):
            raise SystemExit(f"Card {index} must be a JSON object.")
        missing = REQUIRED_FIELDS - card.keys()
        if missing:
            raise SystemExit(f"Card {index} is missing fields: {', '.join(sorted(missing))}")
        card_id = card["id"]
        if not isinstance(card_id, str) or not card_id.strip():
            raise SystemExit(f"Card {index}: id must be a non-empty string.")
        if card_id in ids:
            raise SystemExit(f"Duplicate card ID: {card_id}")
        ids.add(card_id)
        for field in NON_EMPTY_STR_FIELDS:
            if not isinstance(card[field], str) or not card[field].strip():
                raise SystemExit(f"{card_id}: {field} must be a non-empty string.")
        for field in NON_EMPTY_LIST_FIELDS:
            items = card[field]
            if not isinstance(items, list) or not items or not all(isinstance(v, str) and v.strip() for v in items):
                raise SystemExit(f"{card_id}: {field} must be a non-empty array of strings.")
        if not isinstance(card["complexity"], int) or not 1 <= card["complexity"] <= 3:
            raise SystemExit(f"{card_id}: complexity must be an integer from 1 to 3.")
        if card["visual"] not in VALID_VISUALS:
            raise SystemExit(f"{card_id}: unsupported visual style {card['visual']!r}.")
        if card["accent"] not in VALID_ACCENTS:
            raise SystemExit(f"{card_id}: unsupported accent {card['accent']!r}.")
        sources = card["sources"]
        if not isinstance(sources, list) or not sources:
            raise SystemExit(f"{card_id}: at least one source or related standard is required.")
        for source in sources:
            if (
                not isinstance(source, dict)
                or not isinstance(source.get("label"), str)
                or not source["label"].strip()
                or not isinstance(source.get("url"), str)
                or not source["url"].strip()
            ):
                raise SystemExit(f"{card_id}: every source must have non-empty 'label' and 'url'.")
    return cards


def main() -> None:
    if SOURCE.stat().st_size > 314_572_800:
        raise SystemExit("Catalog exceeds 300 MiB; only file metadata was inspected.")
    cards = validate_cards(json.loads(SOURCE.read_text(encoding="utf-8")))

    payload = json.dumps(cards, ensure_ascii=False, separators=(",", ":"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(f"window.GAMEFX_CATALOG = {payload};\n", encoding="utf-8", newline="\n")
    print(f"Built {len(cards)} cards -> {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
