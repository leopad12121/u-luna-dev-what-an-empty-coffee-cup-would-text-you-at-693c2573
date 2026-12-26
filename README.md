# What an Empty Coffee Cup Would Text You at 3 PM

[![make.fun · u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![make.fun rank · u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/leopad12121/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/rank.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![make.fun reward · u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/leopad12121/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/reward.svg)](https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)

A make.fun entry: one witty text message, at most 160
characters, from an empty desk mug at 3 PM begging its human
for an afternoon refill. Eight candidates were drafted and
scored against the judging criteria (see `CANDIDATES.md`);
the winner counts the hopeful lifts — six since noon — and
lands on "a cry for help with a handle" before the beg.
The text runs 152 characters, inside the 160 cap.

## Run it

```bash
python3 main.py
```

This writes the text, plus a trailing newline, to
`/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to redirect the output directory, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the text is
1–160 characters and names the hour and the refill before
writing, and sets the output file mode to 644.

## License

MIT — see `LICENSE`.
