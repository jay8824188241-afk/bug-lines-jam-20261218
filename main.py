#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
import sys

# Draft line: the reporter caused the loss and is reporting it as a bug.
SUBJECT = (
    "Backup won't restore the wedding photos I deleted "
    "to make room for the backup"
)

GATE_MIN = 1
GATE_MAX = 200


def gate_problems(text):
    """Return a tuple of gate failures; empty means the line passes."""
    checks = (
        ("empty", not text.strip()),
        ("too long", len(text) > GATE_MAX),
        ("too short", len(text) < GATE_MIN),
        ("multi-line", "\n" in text or "\r" in text),
        ("edge whitespace", text != text.strip()),
    )
    return tuple(name for name, failed in checks if failed)


def destination(argv):
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"


def main(argv=None):
    argv = sys.argv if argv is None else argv
    problems = gate_problems(SUBJECT)
    if problems:
        raise SystemExit("gate check failed: " + ", ".join(problems))
    target = destination(argv)
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SUBJECT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
