#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single original horoscope line (under 160 characters) to
/output/entry.txt, as the competition requires.
"""

import os

HOROSCOPE = (
    "Leo: the stars say your code review will pass everything "
    "— except the one line you were proudest of."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
