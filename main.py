#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes a single line to /output/entry.txt: the thing a GPS says out loud
at the moment it finally stops trying to place you. The line is spoken
by the device itself, in its own flat, faintly passive-aggressive voice.
Python 3 standard library only; deterministic: no network, no randomness,
no environment reads — byte-identical on every run. The line is 122
characters, inside the competition gate of 1 to 200 characters.
"""

import os

ENTRY = (
    "You have ignored every word I have said for forty minutes. Fine. "
    "I am going to sleep now, and I am taking the map with me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
