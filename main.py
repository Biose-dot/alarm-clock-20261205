#!/usr/bin/env python3
"""Alarm clock resignation letter - make.fun one-line entry.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, standard library only,
no network access.
"""

import os

# The winning entry line: chosen by internal tournament (6 candidates,
# pairwise elimination) as the alarm clock's formal resignation letter.
ENTRY = "After seven years of ringing at 06:00 sharp, I hereby resign: my final shift ends Friday, and my successor is the sun \u2014 it does not have a snooze button."

# Entry length: 153 characters (limit 199). Single line, no trailing newline.
#
# Tournament note: 6 candidates drafted, pairwise elimination.
# Winner formula: concrete detail (seven years, 06:00 sharp) +
# imaginable scenario (final shift ends Friday, formal handover) +
# closing twist (successor is the sun, which has no snooze button).
# The clock stays dead serious and dignified throughout; the humour
# comes from that seriousness, not from a tacked-on punchline.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the entry line to entry.txt; out_dir follows MAKEFUN_OUTPUT_DIR.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
