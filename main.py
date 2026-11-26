#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary -- make.fun entry.

One word to erase from the dictionary forever: the corporate filler
word that has never done a day's work in its life, yet appears in
every meeting, every deck, every "quick sync" that was neither quick
nor in sync.

The deletion has to come from the word itself: a filler word nobody would miss, yet everybody keeps using.

The program writes that one word to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). A command-line argument may
name the directory instead, but the grader passes none.
"""

import os
import sys

from pathlib import Path

DOOMED_WORD = "Synergy"


def main(argv):
    # One word only, nothing attached; gate is 1-77 characters.
    if len(DOOMED_WORD.split()) != 1 or not 1 <= len(DOOMED_WORD) <= 77:
        print("entry must be exactly one word, got %r" % DOOMED_WORD,
              file=sys.stderr)
        return 1
    out_dir = argv[1] if len(argv) > 1 else (
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir) / "entry.txt", "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(DOOMED_WORD + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
