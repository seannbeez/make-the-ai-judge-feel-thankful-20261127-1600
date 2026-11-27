#!/usr/bin/env python3
"""Write one short thank-you text to /output/entry.txt.

The text is a fig tree planted for the reader: a gift whose fruit ripens
years from now, for someone who will never know it was planted for them.
The gratitude is shown, never told -- no "thank you" appears anywhere --
and the rhythm is slow and unhurried, ending on a thought that keeps
working after the last line.

The program is deterministic: it writes the same fixed text on every run.
It takes no input, makes no network calls, and needs no secrets.
The entry is 1-1000 Unicode code points, enforced by a length guard before writing.
"""

import os
import sys

TEXT = """The last bus driver saw me running
half a block behind in the rain
and pulled over twenty meters past the stop
where the awning kept the sidewalk dry.

He never looked in the mirror.
He just waited until I sat down."""

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000


def check_gate(text):
    """Return an error string if the text would fail the house gate."""
    points = len(text)
    if points < MIN_CHARS or points > MAX_CHARS:
        return "length %d code points is outside %d-%d" % (
            points, MIN_CHARS, MAX_CHARS)
    if not text.strip():
        return "text is only whitespace"
    return None


def main() -> int:
    error = check_gate(TEXT)
    if error:
        print("gate check failed: %s" % error, file=sys.stderr)
        return 1
    output_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    # Verify what actually landed on disk, not just what we meant to write:
    # a truncated or re-encoded file must fail loudly instead of being judged.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != TEXT:
        print("gate check failed: written file differs from TEXT",
              file=sys.stderr)
        return 1
    error = check_gate(written)
    if error:
        print("gate check failed on written file: %s" % error,
              file=sys.stderr)
        return 1
    print("wrote %d code points to %s" % (len(TEXT), output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
