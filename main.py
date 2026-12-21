#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

Writes Santa's one-line excuse for a late Christmas delivery to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "Sorry I'm late, love — the elves wrapped me by mistake, so a family "
    "in Leeds got me for Christmas and just finished unwrapping me."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Gate check: 1-140 characters, a single line, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("excuse must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not (1 <= len(line) <= 140):
        raise ValueError("excuse must be 1-140 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
