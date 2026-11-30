"""One Word for Monday: a new name for the first working day.

Launchday renames Monday as the day things take off, not the day
things drag. It reads as a name, says briskly out loud, and slides
into any sentence where Monday would go: see you Launchday. The
word borrows the energy of a countdown -- Monday stops being a
wall and becomes a starting line.

The program is deterministic: the same word is written on every
run, so both grading runs produce identical output.
"""

import os

LINE = "Launchday"

MAX_CHARS = 20


def validate(line):
    """Enforce every gate the brief puts on the entry word.

    Gates: non-empty, no leading or trailing whitespace, at most
    20 characters, exactly one word with no spaces, no control
    characters, not only whitespace, and alphabetic only.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if " " in line or "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one word with no spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not line.isalpha():
        raise ValueError("entry must be a single alphabetic word")
    return line


def main():
    line = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
