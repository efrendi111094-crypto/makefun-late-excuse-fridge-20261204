#!/usr/bin/env python3
"""The funniest late-for-work excuse in one line, at most 120 characters.

The angle is fresh on purpose: no traffic, no alarm, no flat tyre.
A smart fridge with opinions about breakfast etiquette locks the front
door until its owner sits down and eats like an adult — a concrete
detail, spoken the way someone would actually say it at the office door.
"""

import sys

EXCUSE = (
    "Sorry I'm late — my smart fridge locked the front door until I sat "
    "down and ate breakfast like an adult."
)
CHAR_LIMIT = 120
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text (no trailing newline counted) and any stray newline inside
    the excuse is collapsed away by the split-join instead of slipping
    through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        sys.exit("excuse must not be empty")
    if len(squashed) > CHAR_LIMIT:
        sys.exit(f"excuse is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    if "late" not in squashed.lower():
        sys.exit("excuse must actually say the author is late")
    return squashed


def run() -> int:
    excuse = one_line(EXCUSE)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(excuse + "\n")
    print(f"{excuse} ({len(excuse)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
