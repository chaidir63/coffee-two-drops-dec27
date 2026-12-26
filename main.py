#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note"""

import os
import sys

TEXT = (
    "Thank you for saving exactly two drops for the 9 a.m. meeting; "
    "I have left a tiny spoon so all six of us can share the tasting."
)

CANDIDATE_PATHS = (
    "/output/entry.txt",
    "./output/entry.txt",
)


def validate(text: str) -> bool:
    """Return True when text is non-blank and within 1..180 characters."""
    stripped = text.strip()
    return bool(stripped) and 1 <= len(stripped) <= 180


def write_entry(path: str) -> None:
    """Write TEXT + newline as UTF-8, creating parent directories."""
    parent = os.path.dirname(path) or "."
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


def main() -> None:
    if not validate(TEXT):
        sys.exit(1)

    for candidate in CANDIDATE_PATHS:
        try:
            write_entry(candidate)
            break
        except (OSError, IOError):
            continue
    else:
        sys.exit(1)

    print(f"Wrote {len(TEXT.strip().encode('utf-8'))} bytes to {candidate}")
    sys.exit(0)


if __name__ == "__main__":
    main()
