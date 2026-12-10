#!/usr/bin/env python3
"""Funniest error message for real life: a grocery bag failure."""

import os

ENTRY = "ERROR 0x2BAG-FAIL: Grocery bag handle surrendered at maximum distance from car; eggs have executed an emergency pavement landing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
