#!/usr/bin/env python3
"""The Dog Reviews the Mailman - one-line dog review, program/v1.

Writes the chosen review (144 characters, one line, no trailing
newline) to <output>/entry.txt and validates the competition gate
inside the program: UTF-8 text, 1-200 characters, a single line,
not only whitespace. Exits nonzero instead of writing a bad file.

Only the *contents* of the output directory are ever cleaned - the
directory itself is never removed, so the grader user (uid 65534)
can run this on a directory it does not own.
"""

import os
import shutil
import sys

ENTRY = (
    "One star. Every morning he feeds my house paper through its mouth "
    "and runs before it can bite him. My house cannot chew. "
    "I eat the bills myself."
)


def _clean_contents(directory):
    """Remove everything inside directory, never directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main():
    text = ENTRY
    chars = len(text)
    if chars < 1 or chars > 200:
        print(f"gate fail: {chars} characters, need 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clean_contents(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back what was written and re-check the gate on disk, so a
    # bad write is caught here instead of by the sealed scorer.
    with open(target, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("gate fail: written file differs from entry", file=sys.stderr)
        return 1
    print(f"wrote {target} ({chars} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
