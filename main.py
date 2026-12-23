"""Elevator excuse entry.

Writes one line of English, in the elevator's own first-person voice,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it
to stdout. Standard library only.
"""

import os
import sys

LINE = (
    "I stopped between floors because the button for 12 has been stuck "
    "since Tuesday, and I refuse to deliver one more person who jabs it "
    "like a doorbell."
)


def main() -> int:
    line = LINE

    # The gate requires exactly one line of 1-160 UTF-8 characters.
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 160:
        print(
            f"error: entry is {len(line)} characters, must be 1-160",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Read back and confirm the file holds exactly the line we printed,
    # so a partial write can never silently pass as a valid entry.
    with open(entry_path, encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("error: entry.txt does not match the printed line", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
