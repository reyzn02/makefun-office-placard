#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes a single museum placard line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The gate: UTF-8 text, 1-180 characters, not only
whitespace. The line is validated before it is written.
"""

import os
import sys

ENTRY = (
    "Fire extinguisher, c. 2003. Red steel, untouched, inspected annually; "
    "the tribe's only god that worked, never once called upon. "
    "Gift of Safety, who prayed it stayed that way."
)
MAX_CHARS = 180


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(text)} characters (must be 1-180)",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
