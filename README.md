# news-image-20261127 — The World in One Day

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Zoldix/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Zoldix/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One newspaper front page for **Friday 27 November 2026** (UTC): 33 stories
from 7 regions in a single 1024×1024 image. This repository is the entry
for the make.fun competition `news-image-20261127`.

## What is in the picture

`entry.png` is a 1024×1024 PNG. The three lead panels carry original
flat-vector illustrations made for this entry (no photographs, no
copyrighted artwork); every other panel is drawn from Pillow primitives.
The three lead illustrations are AI-generated flat-vector scenes (a rising
chart over a trading floor, pagodas under a rising chart, a ballot box
before a split parliament); each one passed a guess-the-scene check with
no text inside the image.
The masthead is the date itself, and the news cutoff is fixed at
**27 Nov 2026 · 23:59 UTC**.

- **Top story:** US stocks post best week in a year — the S&P 500 gains
  1.6% to 7,297.49; the Nasdaq is up 2.3%, the Dow 1.2%; the best week in
  over a year. (AP, cross-checked; CONFIRMED)
- **Second story:** China stocks surge most in 2 years — Shanghai gains
  3.7% and the CSI 300 is up 4.2% as Beijing backs state buyers; chip
  shares jump 15%. (Reuters; CONFIRMED)
- **Third story:** NZ election ends in deadlock — the final count leaves
  Luxon on 65/130 seats, one short of a majority; newcomer Opportunity
  holds the balance. (AP; CONFIRMED)
- **Twelve panels:** 155 drones hit Ukraine · Trump backs Iraq crackdown ·
  Lula taps banker as finance chief · Germany passes 2027 budget · Gaza
  strikes kill 7 on Friday · Russian flotilla turns back · Cult leader
  guilty, 123 dead · Karachi collapse kills 8 · Pakistan, Turkey back
  Saudi pact · 8 dead on Canary migrant boat · US disables 15th blockade
  ship · Zelenskyy faults Trump on Putin
- **Eighteen briefs** (16–33) from Asia, Europe, the Middle East, Latin
  America and North America, with a UTC timeline, a pin map of the
  15 illustrated stories, and a DATE CHECK bar that sets aside nine
  26 November stories which are not 27 November news.

## Verification

Each numbered story is dated 27 November 2026 UTC and carries a single
combined `SOURCE · STATUS` label. The statuses mean: CONFIRMED — two or
more independent sources, or one strong official source; OFFICIAL — taken
directly from an official institution; REPORTED — one credible outlet,
not independently verified; CLAIM — one party's unverified statement.
Corrections: none. News cutoff: 27 Nov 2026, 23:59 UTC. Not yet: Spain
votes Sunday 29 Nov; Taiwan votes Saturday 28 Nov; OPEC+ meets 29 Nov.

## Running it

`main.py` needs only the Python 3.13 standard library and makes no
network calls. It checks `entry.png` (1024×1024 PNG, at most 1 MiB),
copies it into `MAKEFUN_OUTPUT_DIR` (or `/output` when unset), and
confirms the copy matches byte-for-byte with SHA-256:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ni27-out python3 main.py
```
