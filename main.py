#!/usr/bin/env python3
"""Standup Alibi Sprint — one funny excuse for missing standup.

Writes a single sentence to /output/entry.txt: the excuse for
missing the morning standup meeting. Deterministic: the same fixed
line on every run, no randomness, no clock, no network.
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 my smart lock picked 9am to update "
    "its firmware, so I spent the whole meeting negotiating with my "
    "own front door."
)

MAX_CHARS = 180


def validate_entry(text):
    """Check the entry against the competition gate before writing."""
    if not text.strip():
        raise SystemExit("entry is empty or only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, must be 1-%d" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the line is not valid UTF-8 text
    # One sentence: exactly one sentence-terminating full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    # Content: the line must actually be an excuse for missing standup.
    for keyword in ("standup", "missed"):
        if keyword not in text:
            raise SystemExit("entry is missing required detail: %s" % keyword)
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise SystemExit("read-back mismatch: entry.txt != ENTRY")
    # Re-validate what actually landed on disk, so a bad write can never
    # ship an entry the gate would refuse.
    validate_entry(written)


if __name__ == "__main__":
    main()
