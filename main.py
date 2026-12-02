#!/usr/bin/env python3
"""Midnight Toast entry: writes the recipe to /output/entry.txt.

The recipe keeps to the brief: one slice of bread, four ordinary pantry
ingredients (peanut butter, honey, chilli flakes, flaky sea salt), and
steps a first-time cook can follow in about two minutes.
"""

import os

ENTRY = """Midnight Honey-Chilli Crunch Toast

One thick slice of white bread. Spread it edge to edge with 1 tbsp crunchy peanut butter. Drizzle 1 tsp honey over it in slow zigzags. Scatter a pinch of chilli flakes and a pinch of flaky sea salt. Toast under the grill (or in a dry pan, medium heat) for 2 minutes, until the edges turn golden and the honey starts to bubble at the corners. Eat it standing up, over the sink, while it is still warm: sweet, salty, nutty, with a slow chilli hum that wakes you right up."""

LIMIT = 600


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    # Write exactly the entry text: no trailing newline, so the gated
    # character count is the count we checked above.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars, limit {LIMIT}]")


if __name__ == "__main__":
    main()
