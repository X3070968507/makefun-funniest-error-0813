#!/usr/bin/env python3
"""Funniest error message for real life: a grocery bag failure."""

import os

ENTRY = "ERROR 0x2BAG: Grocery bag handle failed at maximum distance from car; eggs have deployed to pavement."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
