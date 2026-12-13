"""One Line: The Funniest Excuse for Being Late.

The angle: a calendar invite stamped in another timezone. He did not
show up late at all -- by the clock on his invite he was exactly on
time; the meeting simply happened a day early relative to where his
calendar said he was, in a place where it is still yesterday.

Output contract (do not break):
- Running this module writes exactly one line plus one trailing
  newline to /output/entry.txt and exits 0; argv is ignored.
- write_entry(output_path) is the importable seam for tests: it
  validates the line (single line, 1..MAX_LINE_CHARS chars) before
  creating parent directories and writing UTF-8 with LF endings.
- Standard library only; no network, no clock, no randomness, so
  repeated runs are byte-identical.
"""

import os

ENTRY_TEXT = "I wasn't late — the meeting was early: my invite was in a timezone where it's still yesterday."

# One-line bounty gate: the entry must stay a single line within the
# length budget, so validate before anything is written to disk.
MAX_LINE_CHARS = 200


def _validate(text):
    """Assert text is one non-empty line within the character budget."""
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_LINE_CHARS, "entry length out of budget"
    return text


def write_entry(output_path):
    """Write the one-line entry plus a trailing newline to output_path."""
    _validate(ENTRY_TEXT)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


def main():
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
