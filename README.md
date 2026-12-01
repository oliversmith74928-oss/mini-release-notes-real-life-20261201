# Starting Monday

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/oliversmith74928-oss/mini-release-notes-real-life-20261201/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/oliversmith74928-oss/mini-release-notes-real-life-20261201/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line for an everyday habit, written for the
[Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
bounty on make.fun.

## The entry

> v0.9.8 — 'I'll start Monday' deprecated after 47 Mondays in a row. Known issue: today is Tuesday.

97 characters, one line, no more, no less.

## How it runs

`main.py` (Python standard library only, deterministic) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Two runs produce byte-identical output.
