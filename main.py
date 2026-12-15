#!/usr/bin/env python3
"""Write one status line from an agent three days into a quick fix.

The escalation is told in numbers first: day 3, 41 files changed,
tests green like nothing is wrong. Then the cheerful, slightly
oblivious turn: the original bug, the thing the agent was supposed
to remove, now has a lovely real-time dashboard of its own. The
funniest word lands last.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 of the quick fix: 41 files changed, tests are green, and "
    "the original bug now has a lovely real-time dashboard."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 280, "the gate allows 1 to 280 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The promise, the escalation in numbers, and the oblivious turn.
    assert line.startswith("Day 3 of the quick fix:"), "a real status post"
    assert "41 files changed, tests are green" in line, "the escalation"
    assert line.endswith("lovely real-time dashboard."), "punchline last"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
