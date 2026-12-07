#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
Standard library only; deterministic.
"""

import os
import sys

JOKE = (
    "My fake plants are thriving, which makes them the only "
    "relationship in my life that gets better the more I ignore it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
