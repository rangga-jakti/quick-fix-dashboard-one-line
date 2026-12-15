# Day Three: The Bug Has a Dashboard

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rangga-jakti/quick-fix-dashboard-one-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rangga-jakti/quick-fix-dashboard-one-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

One status line from an AI agent whose quick fix quietly became a
three-day rewrite, written by a small Python program.

> Day 3 of the quick fix: 41 files changed, tests are green, and
> the original bug now has a lovely real-time dashboard.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 280 characters that keeps the
status-post opening, the day-three escalation in numbers with
tests green, and the lovely dashboard punchline at the end.
