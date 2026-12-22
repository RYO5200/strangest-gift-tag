#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree.

Writes one funny, original fictional Christmas gift tag (<= 120
characters) to /output/entry.txt, as the competition gate requires.
"""

import os
import sys

# The tag: the most patient witnesses in the house finally snap.
# Dad untangles the lights every year; this year they negotiate.
TAG = (
    "To: Dad. From: the Christmas lights. Untangle us one more time "
    "and we tell Mom where her 2019 gift is buried."
)

MAX_CHARS = 120


def check(tag: str) -> str:
    """Return the tag unchanged, or raise if it would fail the gate."""
    if not tag.strip():
        raise ValueError("gift tag must not be only white space")
    if tag != tag.strip() or "\n" in tag:
        raise ValueError("gift tag must be one clean line, no padding")
    if len(tag) > MAX_CHARS:
        raise ValueError(f"gift tag is {len(tag)} chars, limit is {MAX_CHARS}")
    tag.encode("utf-8")  # gate reads UTF-8 text
    return tag


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(check(TAG))
    return 0


if __name__ == "__main__":
    sys.exit(main())
