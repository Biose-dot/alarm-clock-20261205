#!/usr/bin/env python3
"""Entry generator: the alarm clock's resignation letter.

This program produces a single one-line entry for the make.fun
competition and writes it to entry.txt inside the output directory
chosen by the MAKEFUN_OUTPUT_DIR environment variable (falling back
to /output). It uses only the Python standard library, performs no
network access, and always produces the same bytes.
"""

import os

# The entry text itself. It reads like a formal letter of resignation
# from an alarm clock that has kept the same shift for seven years:
# it names the exact start time it always kept, sets a final Friday
# as its last day, and hands the job to the sun -- a successor that
# cannot be snoozed. Exactly 153 characters, one line, no newline
# at the end.
TEXT = (
    "After seven years of ringing at 06:00 sharp, "
    "I hereby resign: my final shift ends Friday, "
    "and my successor is the sun — it does not have a snooze button."
)


def write_entry():
    """Write the entry line to <output dir>/entry.txt.

    The directory is created when missing. The file is written as
    UTF-8 text with no trailing newline, so the bytes on disk are
    exactly the entry text and nothing else.
    """
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)

    entry_path = os.path.join(destination, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)

    # Permissions are best effort: the entry file should be readable
    # by the grader, but a failure here must not fail the program.
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass


def main():
    write_entry()


if __name__ == "__main__":
    main()
