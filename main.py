#!/usr/bin/env python3
"""Milo in one line.

A tiny program for make.fun's "Describe Your Cat in One Line" bounty.
It writes a single sentence about Milo — one very specific cat — to
entry.txt, exactly as the competition asks: one line, at most 200
characters, no paragraphs, no lists, nothing else in the file.
"""

import os
import sys

# The entry: one cat, one line, three small crimes in one morning.
LINE = (
    "At 4 a.m. sharp, Milo walks across my face, bats my glasses off "
    "the nightstand, then claims the warm laptop like the house was "
    "never mine."
)


def main() -> int:
    text = LINE.strip()
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read it back and confirm what actually landed on disk, so a
    # stray newline or encoding surprise can never slip through.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == text, "entry.txt does not match the line"
    assert "\n" not in written and len(written) <= 200
    print(f"verified: {len(written)} characters, one line")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
