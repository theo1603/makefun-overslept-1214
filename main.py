#!/usr/bin/env python3
"""Write a one-line excuse for oversleeping."""

import os

LINE = (
    "My alarm woke Dream Me; he showered, commuted, and clocked in, "
    "so I assumed we had it covered."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one line")
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry must be 1-120 characters")

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
