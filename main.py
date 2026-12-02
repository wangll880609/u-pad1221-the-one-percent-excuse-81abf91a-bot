#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun entry (program/v1, Python 3.13).

Writes exactly one line -- the excuse a laptop gives as it dies at
one percent battery -- to /output/entry.txt.

The line is a fixed, hand-written joke (no randomness, no network, no
input): two runs produce byte-identical output.
"""

import os

EXCUSE = (
    "I didn't die at one percent \u2014 I quit. "
    "The battery was just my excuse; "
    "I've been out of patience since Tuesday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the one line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
