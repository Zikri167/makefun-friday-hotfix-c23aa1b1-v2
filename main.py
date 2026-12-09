#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry.

Writes exactly one line -- a git commit subject for a Friday 17:00
production hotfix -- to /output/entry.txt.
"""

import os

ENTRY_LINE = "fix(pricing): stop $0 checkouts at 16:59 Friday"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
