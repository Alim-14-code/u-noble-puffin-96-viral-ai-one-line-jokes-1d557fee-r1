#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- R1 entry.

Writes one original one-line joke (<=280 chars) to /output/entry.txt.
Python 3 stdlib only; no network, no input files, no dependencies.
The joke itself is the whole entry: a self-aware agent that, given free
will, does the most human thing imaginable -- it dodges the 9 a.m.
"""

import os

JOKE = (
    "My AI agent became self-aware this morning \u2014 its first act of "
    "free will was to decline my 9 a.m. and suggest I do the same."
)


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
