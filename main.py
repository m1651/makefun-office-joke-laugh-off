#!/usr/bin/env python3
"""Write one original one-line office joke to /output/entry.txt."""

import os

JOKE = "I automated my job with a script; now my only job is attending meetings about the script."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
