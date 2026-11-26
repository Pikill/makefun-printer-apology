#!/usr/bin/env python3
"""The Printer Apology: one deadpan line from the office printer.

The line is built from three beats, in order: the apology, the
confession, and the punch. The printer owns the jam, then admits it
peeked at the ending, then refuses to print another word -- the one
protest a printer can actually make. No network, no randomness, the
same bytes on every run.
"""

import os

APOLOGY = "Sorry I jammed on page 99 of 100."
CONFESSION = "I peeked at the ending"
PUNCH = "and refused to print another word."


def assemble(apology, confession, punch):
    """Join the three beats into the single entry line."""
    return " ".join([apology, confession, punch])


def guard(line):
    """Refuse anything the gate would refuse: empty, overlong, multiline."""
    if not line.strip():
        raise SystemExit("entry is empty")
    if len(line) > 120:
        raise SystemExit("entry over 120 characters: %d" % len(line))
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be one line")
    line.encode("utf-8")
    return line


def main():
    line = guard(assemble(APOLOGY, CONFESSION, PUNCH))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
