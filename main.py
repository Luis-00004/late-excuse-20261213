"""One Line: The Funniest Excuse for Being Late.

The angle: a calendar invite stamped in another timezone. He did not
show up late at all -- by the clock on his invite he was exactly on
time; the meeting simply happened a day early relative to where his
calendar said he was, in a place where it is still yesterday.
"""

import os

ENTRY_TEXT = "I wasn't late — the meeting was early: my invite was in a timezone where it's still yesterday."


def write_entry(output_path):
    """Write the one-line entry plus a trailing newline to output_path."""
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


def main():
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
