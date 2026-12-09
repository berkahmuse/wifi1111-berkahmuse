#!/usr/bin/env python3
"""Write this entry's single-line Wi-Fi password joke.

The program is deterministic, uses only the standard library, and
writes UTF-8 text to /output/entry.txt (override the directory with
the OUTPUT_DIR environment variable for a local run).
"""

import os


LINE = (
    "I set the Wi-Fi password to 'lookundertherouter.' "
    "The sticky note under it just says 'nice try.'"
)


def emit() -> str:
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be one line of 1-140 characters")
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


if __name__ == "__main__":
    emit()
