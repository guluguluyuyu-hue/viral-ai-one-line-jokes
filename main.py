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
    # Gate self-check: the entry must be exactly one non-empty line of
    # 1-280 characters before it is written out.
    text = JOKE.strip()
    if not text or "\n" in text or len(text) > 280:
        raise ValueError(
            f"entry failed gate: expected one line of 1-280 chars, got {len(text)}"
        )
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
