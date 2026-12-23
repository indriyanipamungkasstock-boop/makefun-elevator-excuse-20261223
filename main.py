"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes a single original excuse (one line, 160 characters or fewer) to
/output/entry.txt, in the elevator's own first-person voice.
"""

import os

EXCUSE = (
    "I stopped between floors because the button for 12 has been stuck "
    "since Tuesday, and I refuse to deliver one more person who jabs it "
    "like a doorbell."
)


def main() -> None:
    # The gate requires 1-160 characters, so enforce it before writing.
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must be exactly one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
