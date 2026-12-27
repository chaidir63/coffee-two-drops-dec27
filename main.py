#!/usr/bin/env python3
"""make.fun bounty u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98:
Tiny Spoon for Six: Two Drops Saved for the 9 A.M. Meeting.
"""

import os
import sys

TEXT = (
    "Thank you for saving exactly two drops for the 9 a.m. meeting; "
    "I've left a tiny spoon and a sign-up sheet\u2014two drops, six names, "
    "may the best colleague win."
)

CANDIDATE_PATHS = (
    "/output/entry.txt",
    "./output/entry.txt",
)

MAX_LENGTH = 180


def validate(text: str) -> bool:
    """Return True when text is a single non-blank line of 1..180 stripped chars."""
    if "\n" in text or "\r" in text:
        return False
    stripped = text.strip()
    return bool(stripped) and 1 <= len(stripped) <= MAX_LENGTH


def write_entry(path: str) -> int:
    """Write TEXT + newline as UTF-8 to path, creating parents. Return bytes written."""
    parent = os.path.dirname(path) or "."
    os.makedirs(parent, exist_ok=True)
    payload = (TEXT + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    return len(payload)


def main() -> None:
    if not validate(TEXT):
        print("TEXT failed validation (must be one non-blank line <= 180 chars)",
              file=sys.stderr)
        sys.exit(1)

    for candidate in CANDIDATE_PATHS:
        try:
            written = write_entry(candidate)
        except OSError:
            continue
        print(f"Wrote {written} bytes to {candidate}")
        sys.exit(0)

    print("No writable output path", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
