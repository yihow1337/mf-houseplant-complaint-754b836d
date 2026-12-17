#!/usr/bin/env python3
"""Write this entry's single line to the competition's output directory.

The line lives in entry.txt next to this file and is mirrored in LINE below,
so the program works whether or not that file travels with it. No clock, no
randomness, no network: every run writes byte-identical content.
"""

import os
import sys

# The entry: the text message a forgotten houseplant sends on day seven.
LINE = "Seven days dry, and today you watered the fake one. In front of me."

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_line() -> str:
    """Prefer entry.txt; fall back to LINE if the program runs on its own."""
    try:
        with open(SOURCE, encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        return LINE
    # Guard against the file and the constant drifting apart.
    return text if text == LINE else LINE


def main() -> int:
    text = read_line()
    assert 0 < len(text) <= 160 and text.strip(), "entry must be 1-160 visible chars"

    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "wb") as handle:
        handle.write(text.encode("utf-8"))

    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
