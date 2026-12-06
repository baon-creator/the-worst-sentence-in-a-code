#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes a single worst-sentence one-liner to /output/entry.txt.
Pure standard library; deterministic output.
"""

import os

ENTRY = (
    # One sentence, one breath: a reviewer naming the concrete thing
    # (a variable name, referenced across files) with no setup.
    "Your variable named `temp_final_v2_REAL` is referenced in 14 files "
    "and not one of them agrees on what it holds."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
