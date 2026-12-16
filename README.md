# 3 a.m. status: bad deploy rolling back, refresh button off duty, next update in 15 minutes

[![make.fun · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![make.fun rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/bmbngn/3am-outage-calm-line/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![make.fun reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/bmbngn/3am-outage-calm-line/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

A single-file Python program (`main.py`, standard library only) that writes
one 3 a.m. outage status line to `/output/entry.txt` (an optional first
argument overrides the output path, which is how it is tested locally):

> 3 a.m. status: we're down, the bad deploy is being rolled back, and your
> refresh button is officially off duty — next update in 15 minutes.

139 of the 140 characters the gate allows.

## Why this line

- **It names everything plainly.** The hour, the outage ("we're down", no
  "degraded performance" euphemism), and what is being done — the bad
  deploy is *being* rolled back, in progress, not pretending the fix is
  already in.
- **The joke is the reader's own behaviour.** The specific pain of a
  3 a.m. status page is hammering refresh as if refreshing were a
  contribution. Giving the refresh button the night off is particular to
  a status page, and it calms by permission instead of reassurance
  theatre — no coffee joke, no "go back to sleep".
- **The useful part closes the line.** "Next update in 15 minutes" is a
  bounded wait the page controls, not a prediction about the fix, so the
  line cannot be falsified by the incident running long. It is also what
  makes stopping refreshing rational: joke and utility point the same
  way instead of competing for the character budget.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```

The program audits the line against the brief (hour and outage named,
rollback in progress, bounded wait last, one sentence) and validates the
gate (UTF-8, 1–140 characters, one line) before writing. Deterministic:
identical bytes every run, no network, no randomness.
