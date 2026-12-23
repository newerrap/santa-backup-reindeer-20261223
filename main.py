#!/usr/bin/env python3
"""santa-backup-reindeer-20261223 — make.fun one-line naming entry.

The whole entry is the single line below. The program's only job is to
write it, verbatim and without a trailing newline, to /output/entry.txt
per the competition contract (UTF-8, 1-160 characters, not whitespace).
"""

import os
import sys

# The entry: Santa's backup reindeer, named for the insurance concept —
# you only pay him out when Rudolph's nose burns out. A colon (1 byte)
# replaces the em-dash (3 bytes): same read aloud, and the leaderboard
# tie-break on exact rate ties is the smaller text in bytes.
ENTRY = (
    "Santa's backup reindeer is 'Deductible': you only pay him out "
    "when Rudolph's nose burns out."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Gate-check the entry before writing, so a bad line never ships."""
    if not line.strip():
        raise SystemExit("entry is whitespace-only")
    if len(line) > 160:
        raise SystemExit(f"entry is {len(line)} chars, limit is 160")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    sys.exit(main())