#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — entry program.

Writes one line, the single worst sentence someone could hear in a code
review, to the grader's output location (/output/entry.txt, or
$MAKEFUN_OUTPUT_DIR).

Deterministic: the same line on every run. No network, no randomness,
no writes outside the output directory. The output directory itself is
never deleted and never chmodded; only the entry file inside it is
created (mode 0644).

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
from pathlib import Path

# The line, picked against the judge brief in RULES.txt ("The judge"):
# unmistakably one code-review sentence (a reviewer speaking to the
# author about this PR), the laugh turns on recognition (the deleted
# test that was the only guard, and the bug coming straight back),
# specific about a concrete thing (a test, a bug, this morning), one
# breath with no setup, and fresh — no stock "doesn't compile" or
# "works on my machine". Revision: cut "The test ... was" to the
# direct second-person "You deleted", which sounds like a real
# utterance across the desk and lands the accusation in the first
# two words. 84 characters, inside the 1-280 gate.
LINE = "You deleted the only test that caught this bug, and it caught it again this morning."

# Gate caps from RULES.txt: UTF-8 text, 1 to 280 characters, not only
# white space. The trailing newline the program writes keeps the file
# at 85 bytes, still well inside the cap.
MAX_CHARS = 280


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    text = LINE + "\n"
    assert 1 <= len(LINE) <= MAX_CHARS, "line outside gate"
    assert LINE.strip(), "line must not be only white space"
    entry.write_text(text, encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
