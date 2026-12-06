#!/usr/bin/env python3
"""One-liner entry for 'The End Is Nigh' (funniest doomsday).

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) as UTF-8, after asserting the entry gate:
single line, 1-200 characters, not only whitespace.
"""

import os
import sys

LINE = "31 December 2027: the world ends at midnight because the calendar runs out of pages and nobody bought a new one."


def validate_line(line: str) -> str:
    """Enforce the entry gate: one line, 1-200 chars, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry length %d outside 1-200" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def entry_path() -> str:
    """Resolve the output file from $MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = validate_line(LINE)
    out_path = entry_path()
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    print("Wrote %d-char entry to %s" % (len(line), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
