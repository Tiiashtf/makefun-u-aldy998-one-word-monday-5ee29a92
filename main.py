#!/usr/bin/env python3
"""One Word Monday — a single word that sums up Monday.

After a weekend away from the working world, Monday is a re-entry:
the small, fiery business of coming back down to earth and getting
on with the week. One word, seven letters, no explanation needed.
"""

import os

WORD = "reentry"
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 16 characters, not only
    # whitespace. Fail loudly here rather than ship an invalid entry.
    if not (1 <= len(WORD) <= 16 and WORD.strip()):
        raise SystemExit(f"entry word fails the gate: {WORD!r}")
    # Create the output directory if it is missing, but never remove
    # the directory itself: the grader may own it.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the directory's contents, then write the entry.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
