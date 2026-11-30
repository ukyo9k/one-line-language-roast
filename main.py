"""One-Line Language Roast: a single-line Rust borrow checker roast.

This entry writes exactly one roast line to /output/entry.txt. The line
is a joke about Rust's borrow checker acting like a strict bouncer.
The program is deterministic, uses only the Python standard library,
and refuses to write anything that is not a single short line.
"""

ENTRY = "Rust's borrow checker is the only bouncer who throws you out of your own party for touching your own drink."

MAX_LINE_LENGTH = 160

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check that a line is a valid single-line entry.

    A valid entry is non-empty, contains no newline characters, and is
    no longer than MAX_LINE_LENGTH characters. Anything else raises
    ValueError so a bad line is never written to disk.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError("entry must be at most 160 characters")


def write_entry(line):
    """Validate a line and write it plus one trailing newline."""
    validate(line)
    import os

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
