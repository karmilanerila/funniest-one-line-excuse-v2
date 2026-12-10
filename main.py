#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (variant 2) -- make.fun entry.

Emits one excuse line to entry.txt. The excuse is the lift/cello line:
a different mechanism family from the V1 plant line (social politeness
compounding a mechanical failure, instead of devoted waiting).

Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when the
variable is set, otherwise /output/entry.txt.
"""

import os
import sys

LINE = (
    "The lift took me to the basement, opened, and a man got in "
    "with a cello. I rode to the roof out of politeness."
)

LIMIT = 200
NAME = "entry.txt"


def target():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, NAME)


def render():
    text = " ".join(LINE.split())
    return text


def run():
    text = render()
    if not text:
        sys.exit("line must not be empty")
    if "\n" in text or "\r" in text:
        sys.exit("line must be exactly one line")
    if len(text) > LIMIT:
        sys.exit("line too long: %d chars" % len(text))
    dest = target()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as out:
        out.write(text.encode("utf-8"))
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    run()
