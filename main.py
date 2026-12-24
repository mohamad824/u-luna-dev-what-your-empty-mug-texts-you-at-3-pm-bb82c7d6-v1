#!/usr/bin/env python3
"""make.fun entry: an empty mug texts its drinker at 3 PM."""

from pathlib import Path

ENTRY = "3 PM performance review: refill quota missed. Refill me immediately. Consequence: you will be cranky at the 4 PM stand-up."
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS, MAX_CHARS = 110, 160


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, f"entry length {len(text)} not in [{MIN_CHARS}, {MAX_CHARS}]"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters, cap {MAX_CHARS})")


if __name__ == "__main__":
    main()
