# One Line: The Fridge at Midnight

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03) [![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/qsc985/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard) [![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/qsc985/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

Entry for the make.fun bounty **One Line: The Fridge at Midnight**:
the funniest one-sentence take on opening the fridge at midnight, in
at most 280 characters.

## The line

> At midnight I opened the fridge like a slot machine and won the
> emergency cheese I'd hidden from myself, proving past me knew
> exactly who the disaster would be.

The midnight fridge check is a slot-machine pull: same contents as an
hour ago, yet somehow this time might pay out. The jackpot turns out
to be the emergency cheese hidden from its own owner — past me had
already identified the disaster.

## Run

Pure Python 3 standard library, no dependencies:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```

`main.py` writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), asserting it is non-blank, single-line, and
1–280 characters, then verifies the written file round-trips.

## License

MIT — see [LICENSE](LICENSE).
