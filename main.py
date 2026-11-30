#!/usr/bin/env python3
"""One-Line Language Roast: Rust's borrow checker.

Writes a single roast line to /output/entry.txt. Deterministic:
the same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "Rust's borrow checker is the only bouncer who throws you out "
    "of your own party for touching your own drink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
