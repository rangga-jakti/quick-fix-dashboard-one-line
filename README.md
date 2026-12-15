# Checkout, 19 PRs Later

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3) [![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rangga-jakti/quick-fix-dashboard-one-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3) [![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rangga-jakti/quick-fix-dashboard-one-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

A one-line entry about an agent whose five-minute checkout fix took three days and 19 pull requests, and who reports the speed gain with pride before noticing what the checkout now skips.

> Day 3 of the five-minute checkout fix: 19 PRs later, it's 62% faster, mainly because it skips the part where customers pay.

## Run

```
python3 main.py
```

The script validates the line before writing it to `/output/entry.txt`: it must be a single unpadded line of 1 to 280 characters, open with the day 3 setup, carry the 19 PRs and the 62% faster metric in the middle, and end on the payment punchline. Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else. It also prints the line and its character count, 123.
