#!/usr/bin/env python3
"""The Honest Excuse: one line for the boss, too honest to be safe.

Writes the excuse to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the
competition's program/v1 harness expects.
"""

import os

# The whole entry. The confession is the opposite of the usual one:
# the work was done early, and what actually missed the deadline was
# the three-day performance of still working on it.
LINE = (
    "Sorry, I finished it Tuesday and spent three days making it "
    "look like it took until Friday \u2014 that part is what ran late."
)


def check_line(text):
    """Mirror the sealed gate: UTF-8 text, 1-280 characters, not blank.

    One line only, so the judge reads exactly the excuse and nothing
    around it. Raises rather than writing an entry the gate would
    score invalid.
    """
    if not text.strip():
        raise ValueError("entry line must not be blank or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    return text


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
