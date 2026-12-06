#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes a single line — the excuse a developer blurts out in the first
second after deleting the production database — to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
The line is at most 140 characters, per the competition gate.

Python 3 standard library only. Deterministic, no network, no randomness.
"""

import argparse
import os
import sys

# The entry: one line, 86 characters.
ENTRY = (
    "Don't panic — the replica has a full copy. "
    "It's just replicating the delete right now."
)

MAX_CHARS = 140


def output_path() -> str:
    """Return the entry file path from the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line: str) -> None:
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to hold UTF-8 text of 1 to 140
    characters, a single line, and not only white space.
    Raises ValueError on any failure.
    """
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate requires 1 to {MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main(argv=None) -> int:
    """Validate the entry, write it to entry.txt, verify the write."""
    parser = argparse.ArgumentParser(
        description="Write the production-wipe excuse to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Output directory (overrides $MAKEFUN_OUTPUT_DIR).",
    )
    args = parser.parse_args(argv)

    # Validate before writing anything, so a bad line never lands on disk.
    validate(ENTRY)

    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read the file back and confirm it holds exactly the intended line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError(
            f"read-back mismatch: file holds {written!r}, expected {ENTRY!r}"
        )
    validate(written.rstrip("\n"))

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
