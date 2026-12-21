#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

Writes Santa's one-line excuse for a late Christmas delivery to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

# Tightened from the first draft: the under-the-tree image lands the
# joke faster than explaining the family "got" Santa, and "the kids"
# gives the unwrapping a warmer, more specific payoff.
EXCUSE = (
    "Sorry I'm late, love — the elves wrapped me by mistake, so I spent "
    "Christmas under a tree in Leeds until the kids unwrapped me."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Gate check: 1-140 characters, a single printable line.

    Returns the validated line so callers write exactly what was
    checked, never a re-derived or re-formatted variant.
    """
    if not isinstance(line, str) or not line.strip():
        raise ValueError("excuse must be a non-empty string")
    if line != line.strip():
        raise ValueError("excuse must not be padded with whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("excuse must be a single line of printable text")
    if not (1 <= len(line) <= 140):
        raise ValueError("excuse must be 1-140 characters, got %d" % len(line))
    return line


def main():
    line = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
