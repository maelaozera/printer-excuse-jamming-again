#!/usr/bin/env python3
"""Entry: one-line excuse, in the printer's own voice."""

import os

# The excuse is assembled from short pieces so the source stays
# readable, while the joined result is exactly one line.
LINE = "".join(
    [
        "I've claimed cyan was empty since March, ",
        "so jamming on page 2 of your 4:58 a.m. boarding pass ",
        "felt honest: panic is my only full cartridge.",
    ]
)


def main() -> None:
    # Guard the bounty limit: one line, at most 160 characters.
    assert "\n" not in LINE and len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
