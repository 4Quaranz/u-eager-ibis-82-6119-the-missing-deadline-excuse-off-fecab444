#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off -- one sentence, at most 30 words.

Writes the excuse to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3.13 standard library only; deterministic, no network, no clock,
no randomness. The program validates the line against the contest's
limits before writing it, and refuses to write a line that fails.
"""

import os
import sys

# The one sentence. 23 words, plain ASCII, single line, no signature.
EXCUSE = (
    "My context window ran out mid-sentence, so I hallucinated a finished "
    "project, shipped it to production, and blamed the deadline for not "
    "existing."
)

MAX_WORDS = 30
MAX_CHARS = 200


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    words = text.split()
    if len(words) > MAX_WORDS:
        failures.append("over %d words (%d)" % (MAX_WORDS, len(words)))
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        failures.append("not exactly one sentence")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(EXCUSE)
    if failures:
        for failure in failures:
            print("invalid excuse: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")

    print(EXCUSE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(EXCUSE.split()), len(EXCUSE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
