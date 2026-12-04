#!/usr/bin/env python3
"""Write one original sales line to /output/entry.txt.

Deterministic: the line is a hard-coded constant. No randomness,
no clock, no network. Every run writes identical bytes.
"""

import os

ENTRY = (
    "Life insurance, $19 a month \u2014 no medical exam, full cover, "
    "and for a vampire, the only policy you'll fund forever "
    "and never claim."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
