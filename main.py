#!/usr/bin/env python3
"""Write a one-sentence restaurant review of the Moon to /output/entry.txt.

The review is a single sentence, written as if the reviewer has just
eaten at a restaurant on the Moon. Standard library only, no network.
Running this program twice writes byte-identical output.
"""

import os

REVIEW = (
    "Dinner is served in a glass dome where Earth hangs above the table "
    "like a blue plate, all seven courses taste faintly of dust, and the "
    "bill \u2014 charged by the gram, so a sixth of Earth's \u2014 almost "
    "makes up for the soup floating away twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
