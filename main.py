#!/usr/bin/env python3
"""The pillow's alibi: one funny line defending itself in court.

Writes the entry (max 160 characters, one line) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"

# The defence is assembled from its beats: the plea, what the sleeper
# actually did, the incriminating whisper, and the unwanted promotion.
PLEA = "Your Honor, I didn't make him late"
EVIDENCE = [
    "he buried his face in me",
    "whispered 'five more minutes,'",
    "and promoted me to snooze button without a vote or a raise",
]


def build_entry() -> str:
    """Assemble the pillow's courtroom defence from its beats.

    The whispered quote already carries its comma, so the last two
    beats join with a plain space rather than another comma.
    """
    return f"{PLEA}; {EVIDENCE[0]}, {EVIDENCE[1]} {EVIDENCE[2]}."


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    # The alibi needs the courtroom voice and the snooze-button twist.
    for cue in ("Your Honor", "five more minutes", "snooze button",
                "without a vote"):
        if cue not in line:
            raise ValueError(f"entry must keep the {cue!r} cue")
    if line.count(";") != 1 or ".." in line or ",," in line:
        raise ValueError("entry must keep one plea/evidence break, no doubled punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the pillow's alibi entry line."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    line = build_entry()
    try:
        validate(line)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
