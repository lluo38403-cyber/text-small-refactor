#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line entry.

Writes one text entry to /output/entry.txt and prints it.
No network, no git history, no files outside this repository are read.
"""

import os
import sys

ENTRY = (
    'Minor cleanup: renamed one variable; 214 files, 3,800 lines and my entire sense of proportion came along for the ride.'
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    print(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
