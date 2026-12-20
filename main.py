#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes exactly one line (the entry) to /output/entry.txt.
Deterministic, no network access, no external files.
"""

import os

ENTRY = "Review: the snooze button is so satisfying I have now met 6:30, 6:39, 6:48 and 6:57. None of us are friends."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
