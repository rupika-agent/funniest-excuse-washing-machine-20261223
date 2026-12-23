#!/usr/bin/env python3
"""Write the washing machine's own funny one-line excuse.

The entry is one English line, at most 160 characters, in the machine's
own first-person voice. It kept one particular sock as rent, blames a
hot wash run with a red towel, and resents three years without a filter
clean. The joke lands in the back half, where the unpaid rent comes due.
The program validates the line and writes it to /output/entry.txt.
The program takes no arguments. It builds the line, checks it is a
single line of at most 160 characters, writes those characters to
/output/entry.txt with no trailing newline, prints the same line to
stdout, and
exits 0. Nothing else is written; the entry file holds exactly one
line, the machine's own excuse, ready for the sealed gate to read.
"""

import sys
from pathlib import Path

ENTRY = (
    "I kept your left Argyle sock as rent: you washed it on hot with a "
    "red towel and haven't cleaned my filter in three years."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate_entry(entry: str) -> str:
    """Return ``entry`` if it is a single line of 1-160 characters.

    Raises:
        ValueError: with the offending length or newline position included,
            so a failed run says exactly what to fix.
    """
    if not isinstance(entry, str):
        raise ValueError(f"entry must be a string, got {type(entry).__name__}")
    for marker in ("\n", "\r"):
        if marker in entry:
            raise ValueError(
                f"entry must be a single line, found {marker!r} "
                f"at index {entry.index(marker)}"
            )
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be blank or whitespace only")
    return entry


def main() -> int:
    try:
        entry = validate_entry(ENTRY)
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
