#!/usr/bin/env python3
"""One-line review of Earth, written from the Moon's point of view.

The entry line is checked against the one-line gate and then written
to /output/entry.txt and printed, so the file and stdout match exactly.
"""
# lunar edition

import sys
from pathlib import Path

SENTENCE = (
    "Four billion years I pulled your tides in and out, "
    "and the only eyes that ever looked back at me are "
    "already boarding ships to leave."
)

DESTINATION = Path("/output/entry.txt")
CHAR_LIMIT = 140


class GateError(Exception):
    """Raised when the entry line breaks the one-line gate."""


def check_line(line: str) -> None:
    """Raise GateError unless `line` passes the one-line gate."""
    if not line.strip():
        raise GateError("line is blank")
    if len(line) > CHAR_LIMIT:
        raise GateError(
            f"line is {len(line)} characters, over the {CHAR_LIMIT} limit"
        )
    if "\n" in line or "\r" in line:
        raise GateError("line must be a single line")


def publish(line: str, target: Path) -> None:
    """Write `line` to `target` with no trailing newline, then echo it."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    print(line, end="")


def run() -> int:
    try:
        check_line(SENTENCE)
    except GateError as exc:
        print(f"gate failed: {exc}", file=sys.stderr)
        return 1
    publish(SENTENCE, DESTINATION)
    return 0


if __name__ == "__main__":
    sys.exit(run())
