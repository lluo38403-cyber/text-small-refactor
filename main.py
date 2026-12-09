#!/usr/bin/env python3
"""Entry for the make.fun bounty: small refactor, 214 files, one line.

Writes the one-line commit message to /output/entry.txt and prints it to stdout.
Python 3.13 standard library only; no third-party packages needed.
"""

from pathlib import Path

# The bounty entry text, exactly as submitted.
ENTRY_TEXT = (
    "Minor cleanup: renamed one variable; 214 files, 3,800 lines and my "
    "entire sense of proportion came along for the ride."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
