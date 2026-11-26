#!/usr/bin/env python3
"""What the Elevator Would Say — entry program.

Writes one funny line, in the elevator's own voice, to /output/entry.txt.
The line is a single line of at most 120 characters, and it is never
only whitespace, so it passes the competition's gate.
"""

import os

# The elevator, finally getting a word in edgeways.
ENTRY_LINE = "You pressed the button twice like that helps. I saw you. I live in this shaft."


def validate(line):
    """Check the line against the gate before writing it out."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > 120:
        raise ValueError("entry line must be at most 120 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(validate(ENTRY_LINE) + "\n")


if __name__ == "__main__":
    main()
