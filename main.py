#!/usr/bin/env python3
"""One Line, One Whole Story: a complete tiny story in a single line.

A character, a turn, an ending that lands. She keeps the letters he
never sent, then burns them the day his obituary calls him a devoted
husband: the keeping is love, the burning is the verdict, and the
obituary's lie is what makes the earlier words mean more.
"""

import os
import sys

LINE = (
    "She kept the letters he never sent, then burned them "
    "the day his obituary called him a devoted husband."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate: one line, 1-240 chars of UTF-8, nothing but the story itself.
    assert 1 <= len(text) <= 240, f"line must be 1-240 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
