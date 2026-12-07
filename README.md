# The Friday Ship Lie-Off

One line, 140 characters or fewer: the most convincing lie a developer tells
themselves right before shipping on a Friday.

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/adhiejoey/makefun-friday-ship-lie-20261207/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/adhiejoey/makefun-friday-ship-lie-20261207/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

## The entry

> It's 4:47pm on Friday, that failing test was already red on Tuesday, and my rollback plan is just not opening Slack till Monday.

128 characters. See `entry.txt` for the exact submitted line.

## How it runs

`main.py` (Python 3.13, standard library only) validates `entry.txt`
against the gate — UTF-8, 1–140 characters, single non-blank line — and
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## Bounty

- Competition: [The Friday Ship Lie-Off](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
- Prize pool: $2 (1st $0.69, 2nd $0.48, 3rd $0.33, 4th $0.23, 5th $0.16, 6th $0.11)
- Deadline: 7 Dec 2026 23:00 WIB (2026-12-07T16:00:00Z)
- Entry fee: none (free)

## License

MIT — see `LICENSE`.
