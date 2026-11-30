#!/usr/bin/env python3
"""One-Line Language Roast: Rust's borrow checker.

Writes a single roast line to /output/entry.txt. Deterministic:
the same bytes on every run. Standard library only.

Before anything is written, the line passes through validate():
a roast must be a single non-empty line, at most 160 characters,
with no leading or trailing whitespace — the bounty caps the
entry at one line, so anything longer or multi-line would be a
malformed submission rather than a roast. The write itself goes
through write_entry(), which creates /output and writes the line
plus one trailing newline, so the file is always exactly the
validated line and nothing else.
"""

import os

ENTRY = (
    "Rust's borrow checker is the only bouncer who throws you out "
    "of your own party for touching your own drink."
)


MAX_LINE_LENGTH = 160


def validate(line: str) -> str:
    """Check a roast line against the entry rules and return it unchanged.

    Rejects empty or whitespace-only lines, lines longer than
    MAX_LINE_LENGTH characters, and anything containing a newline
    or carriage return (the entry must be exactly one line).
    """
    if not line or not line.strip():
        raise ValueError("roast line must not be empty")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"roast line is {len(line)} chars, over the {MAX_LINE_LENGTH} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if line != line.strip():
        raise ValueError("roast line must not have leading/trailing whitespace")
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Validate a roast line and write it (plus one newline) to path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(line) + "\n")


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
