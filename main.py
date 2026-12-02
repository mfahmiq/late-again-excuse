#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line -- the funniest excuse for being late to work -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then
self-verifies it against the competition gate:

  * UTF-8 text
  * 1 to 159 characters
  * not only whitespace
  * exactly one line

The line is the champion of an internal pairwise tournament over 16
candidate excuses, judged against the published judge brief in weight
order (see TOURNAMENT.md): 15 head-to-head matches, single elimination,
final C4 vs C13. The champion is 128 characters, comfortably inside the
159-character gate, so no padding was added just to fill the line.
Python 3.13, standard library only. Deterministic: the line is a
constant, so every run produces the identical entry, byte for byte.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = "Sorry I'm late — my cat sat on my laptop and sent a resignation email to my old boss, so I spent the morning apologising to him."

MAX_CHARS = 159


def verify(text: str) -> list[str]:
    """Return a list of gate failures; empty means the entry is valid."""
    problems: list[str] = []
    if not text:
        problems.append("entry is empty")
    if not text.strip():
        problems.append("entry is only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the 159 limit")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8: {exc}")
    return problems


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    problems = verify(ENTRY)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    out_path.write_text(ENTRY, encoding="utf-8")

    # Re-read what was actually written and verify the file on disk.
    written = out_path.read_text(encoding="utf-8")
    disk_problems = verify(written)
    if disk_problems:
        for problem in disk_problems:
            print(f"FAIL (on disk): {problem}", file=sys.stderr)
        return 1

    print(f"Wrote {out_path} ({len(ENTRY)} chars, 1 line)")
    print(f"Entry: {ENTRY}")
    print("Gate check: PASS (UTF-8, 1-159 chars, single line, non-blank)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
