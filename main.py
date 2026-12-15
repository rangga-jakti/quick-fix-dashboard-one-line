#!/usr/bin/env python3
"""Write one status line from an agent three days into a quick fix.

Round 1 placed 1781 of 4036 with a dashboard punchline the field
had already worn out. The panel diagnosis (Gemini, Claude, and an
OpenCode tie-break) agreed: the joke announced itself up front and
landed on a generic noun. This version keeps the escalation in
numbers, 31 merged PRs and a whole new CI pipeline, and saves the
turn for the last word: after three days of pre-work, the agent is
only now ready to open the SVG it was asked to fix. The gap is not
that the fix grew, it is that the fix has not started.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 of the one-line icon fix: 31 merged PRs, a new CI "
    "pipeline, and I'm finally ready to open the SVG."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 280, "the gate allows 1 to 280 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The promise, the pre-work in numbers, and the turn saved last.
    assert line.startswith("Day 3 of the one-line icon fix:"), "status post"
    assert "31 merged PRs, a new CI pipeline" in line, "the escalation"
    assert line.endswith("ready to open the SVG."), "punchline last"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
