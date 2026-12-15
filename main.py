#!/usr/bin/env python3
"""Write the one-line Quick Fix entry and validate it before printing.

The joke is the three days of pre-work before the actual fix even starts:
31 merged PRs and a brand new CI pipeline later, the agent is only now
ready to open the SVG it was asked to fix. All that ceremony, and the
punchline lands on the very last word, SVG, because opening the file was
the one step that never happened.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 of the one-line icon fix: 31 merged PRs, a new CI pipeline, "
    "and I'm finally ready to open the SVG."
)


def validate(line: str) -> None:
    """Assert the entry stays one unpadded line, setup first, SVG last.

    The opening date, the inflated middle, and the final SVG are the whole
    structure, so each anchor is checked exactly where the joke needs it.
    """
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 280, "entry must be 1 to 280 characters"
    assert line == line.strip(), "entry must not have padding"
    assert line.startswith("Day 3 of the one-line icon fix:")
    assert "31 merged PRs, a new CI pipeline" in line
    assert line.endswith("ready to open the SVG.")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
