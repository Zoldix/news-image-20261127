# news-image-20261127 — The World in One Day

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Zoldix/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Zoldix/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single-image newspaper front page summing up **Friday 27 November 2026**
(UTC) in 33 stories across 7 regions. Entry for the make.fun competition
`news-image-20261127`.

## The image

`entry.png` — 1024×1024 PNG. The three lead panels use original
flat-vector illustrations generated for this entry (no photos, no
copyrighted images); all other panels are drawn with Pillow primitives.
The masthead is the date itself, with a static news cutoff of
**27 Nov 2026 · 23:59 UTC**.

- **Lead story:** US stocks post best week in a year — S&P 500 gains 1.6%
  to 7,297.49; Nasdaq up 2.3%, Dow up 1.2%; best week in over a year.
  (AP, cross-checked; CONFIRMED)
- **Second main:** China stocks surge most in 2 years — Shanghai gains
  3.7%, CSI 300 up 4.2% as Beijing backs state buyers; chip shares jump
  15%. (Reuters; CONFIRMED)
- **Third main:** NZ election ends in deadlock — Final count leaves Luxon
  on 65/130 seats, one short; newcomer Opportunity holds balance.
  (AP; CONFIRMED)
- **12 panels:** 155 drones hit Ukraine · Trump backs Iraq crackdown ·
  Lula taps banker as finance chief · Germany passes 2027 budget · Gaza
  strikes kill 7 on Friday · Russian flotilla turns back · Cult leader
  guilty, 123 dead · Karachi collapse kills 8 · Pakistan, Turkey back
  Saudi pact · 8 dead on Canary migrant boat · US disables 15th blockade
  ship · Zelenskyy faults Trump on Putin
- **18 briefs** (16–33) across Asia, Europe, the Middle East, Latin
  America and North America, plus a UTC timeline, a pin map of the
  15 illustrated stories, and a DATE CHECK bar excluding nine 26 November
  stories that are not 27 November news.

## How it was checked

Every numbered story is dated 27 November 2026 UTC and carries one
combined `SOURCE · STATUS` label. Statuses: CONFIRMED (2+ independent
sources or a strong official source), OFFICIAL (direct from an official
institution), REPORTED (one credible outlet, not independently verified),
CLAIM (one party's unverified statement). Corrections: none. News cutoff:
27 Nov 2026, 23:59 UTC. Not yet: Spain votes Sunday 29 Nov; Taiwan votes
Saturday 28 Nov; OPEC+ meets 29 Nov.

## Reproduce

`main.py` (Python 3.13, standard library only, no network) copies
`entry.png` from this repository into `MAKEFUN_OUTPUT_DIR` (default
`/output`) after validating that it is a 1024×1024 PNG of at most 1 MiB,
and verifies the copy byte-for-byte with SHA-256.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
