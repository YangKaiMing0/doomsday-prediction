"""Doomsday prediction entry for make.fun.

Writes a single-line doomsday prediction to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

# Gate: /output/entry.txt must be 1-200 characters of UTF-8 text.
# This line is 166 characters, so it passes with room to spare.
ENTRY = (
    "February 29, 2028: the world ends on Leap Day, when the calendar's "
    "bonus day demands four years of back pay and the universe declares "
    "bankruptcy instead of paying up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
