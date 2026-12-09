#!/usr/bin/env python3
"""Write the one-sentence debugging rule to /output/entry.txt.

Stdlib only. Validates the line before writing and verifies it by
reading the file back, so a bad edit fails loudly instead of
shipping an invalid entry.
"""

import os
import sys
import unicodedata

LINE = (
    "Make the smallest change that should move the bug, rerun the "
    "exact failure, and revert anything the bug ignores."
)
EXPECTED_CHARS = 112
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(line)}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line length {len(line)} outside 1..{MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line contains a double space")
    for ch in line:
        if ch == "\t" or unicodedata.category(ch).startswith("C"):
            raise ValueError(f"line contains a control character: {ch!r}")
    # One sentence: exactly one terminal period, at the very end.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line is not exactly one sentence ending in '.'")
    if any(mark in line for mark in ("!", "?", "\n", "\r")):
        raise ValueError("line contains extra sentence punctuation")
    for phrase in ("smallest change", "exact failure", "revert"):
        if phrase not in line:
            raise ValueError(f"line is missing key phrase: {phrase!r}")


def main():
    validate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("read-back mismatch: /output/entry.txt differs")
    print(LINE)
    print(f"OK {len(LINE)} chars, {len(payload)} bytes -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
