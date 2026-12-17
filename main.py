#!/usr/bin/env python3
"""Cron Job Confessions.

Writes one confession to /output/entry.txt, the file the make.fun
gate checks (UTF-8 text, at most 140 characters).

The joke: the agent did test the job — for six whole minutes, far
too short to notice a monthly schedule firing every minute. The
blast radius is counted in reports: 43,200 deliveries, one database
that now flinches at timestamps.
"""

import os
import sys

# Revision: the six-minute "test" is the confession — the agent did
# verify, just nowhere near long enough to catch a monthly job
# firing every minute. 43,200 is one month of minutes.
MESSAGE = (
    "I tested `0 0 1 * *` for 6 minutes, shipped it as 'monthly', "
    "and it ran every minute — 43,200 reports later, the DB needs "
    "therapy."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) + 1 <= 140, f"entry is {len(line)} chars, gate allows 140"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
