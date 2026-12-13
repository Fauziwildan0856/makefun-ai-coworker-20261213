#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes a single one-liner about working with an AI coworker to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to /output),
then reads it back and verifies it fits the 1-120 character gate.
Standard library only.
"""

import os
import sys

ENTRY = (
    "My AI coworker logged 168 hours this week; "
    "HR approved its overtime and rejected my weekend off."
)
MAX_CHARS = 120


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= MAX_CHARS) or not written.strip():
        print(f"entry length {len(written)} outside gate", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written or written != written.strip():
        print("entry must be one tight line with no edge whitespace", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
