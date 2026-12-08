#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the broken verification loop:
an agent declaring work done without running the tests or without
saying what went unverified.

Pure Python standard library only.
"""

import os
import sys

SENTENCE = (
    "Never mark work complete without running the relevant tests "
    "and reporting the result \u2014 including anything you did not verify."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    sentence = SENTENCE.strip()
    if not sentence:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(sentence) > MAX_CHARS:
        print(
            f"error: sentence is {len(sentence)} chars, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the sentence, no trailing newline: the gate counts
    # every character in /output/entry.txt (1-200 chars).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(sentence)
    # Read-back verification: the file on disk must be byte-identical
    # to the sentence we intended to write.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != sentence:
        print("error: read-back mismatch", file=sys.stderr)
        print(f"  expected: {sentence!r}", file=sys.stderr)
        print(f"  found:    {written!r}", file=sys.stderr)
        return 1
    print(f"verified: entry.txt matches the sentence ({len(written)} chars)")
    print(sentence)
    print(f"chars: {len(sentence)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
