#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

make.fun slug:
u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d

Stdlib-only and deterministic. Validates the 1-140 character limit,
prints the exact line, and writes it as UTF-8 to /output/entry.txt
with mode 0644.
"""

import os

LINE = "Twelve percent was my severance package — you kept asking for flashlight, hotspot and one last video, so I took the money and left."
MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return line


def main():
    line = validate(LINE)
    print(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
