#!/usr/bin/env python3
"""The housecat's one-line apology for the coffee on the keyboard.

The cat says sorry, then takes it all back: the keyboard's blinking light
provoked it, and a cat does not apologise to furniture. The joke lands on
the last few words, as the brief asks.

Writes a single standalone sentence to /output/entry.txt (1-200 chars).
Deterministic: no input, no network, no randomness.
"""

import os

APOLOGY = (
    "Sorry I knocked the coffee onto the keyboard, but it kept "
    "blinking at me, and I don't apologise to furniture."
)

# Gate from the competition kit: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space, exactly one line.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check the line against the sealed scorer's gate before writing."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    line = validate(APOLOGY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
