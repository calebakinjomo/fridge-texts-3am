#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes the one line a fridge would text its owner at 3am to
/output/entry.txt. Deterministic, self-contained, stdlib only.
"""

import os

LINE = "it's 3am. you've opened me four times tonight and eaten nothing. even the pickles are judging you."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        # No trailing newline: the file is exactly the line, nothing more.
        f.write(LINE)
    # The grader reads the file as another user: make it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
