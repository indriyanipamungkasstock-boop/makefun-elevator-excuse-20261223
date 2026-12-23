#!/usr/bin/env python3
"""Elevator excuse entry.

Prints the elevator's one-line excuse to stdout and writes the same
single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only.
"""

import os
import sys

EXCUSE = (
    "I stopped between floors because the button for 12 has been stuck "
    "since Tuesday, and I refuse to deliver one more person who jabs it "
    "like a doorbell."
)


def main() -> int:
    line = EXCUSE.strip()
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not line or len(line) > 160:
        print(
            f"error: entry must be 1-160 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")

    # Read back and confirm the file holds exactly the one line we printed,
    # so a partial write can never silently pass as a valid entry.
    with open(entry_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        print("error: entry.txt does not match the printed line", file=sys.stderr)
        return 1

    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
