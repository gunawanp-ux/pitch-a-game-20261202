#!/usr/bin/env python3
"""Entry for make.fun bounty: Pitch a Game in One Line.

Writes one original one-line game pitch to /output/entry.txt.
"""

import os

ENTRY = (
    "The Last Librarian: you shelve books that rewrite themselves inside a burning "
    "library, choosing which stories survive the fire."
)
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
