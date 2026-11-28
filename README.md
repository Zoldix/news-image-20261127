# news-image-20261127 — The World in One Day (SLIM edition)

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Zoldix/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Zoldix/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One newspaper front page for **Friday 27 November 2026** (UTC): the day's
15 main stories from 7 regions in a single 1024×1024 image, set in large
type so the page reads at a glance — and at thumbnail size. This
repository is the entry for the make.fun competition
`news-image-20261127`. (Slim edition: rebuilt 28 Nov 2026 with only the
main stories, replacing an earlier 33-story dense layout.)

## What is in the picture

`entry.png` is a 1024×1024 PNG. The three lead panels carry AI-generated
flat-vector illustrations made for this entry (a rising chart over a
trading floor, pagodas under a rising chart, a ballot box before a split
parliament); each one passed a guess-the-scene check with no text inside
the image. Every other element is drawn from Pillow primitives.
The masthead is the date itself, and the news cutoff is fixed at
**27 Nov 2026 · 23:59 UTC**.

- **Top story:** US stocks post best week in a year — the S&P 500 gains
  1.6% to 7,297.49; the Nasdaq is up 2.3%, the Dow 1.2%. (AP; CONFIRMED)
- **Second story:** China stocks rise most in 2 years — Shanghai gains
  3.7% and the CSI 300 is up 4.2% as Beijing backs state buyers; chip
  shares rise 15%. (Reuters; CONFIRMED)
- **Third story:** NZ election ends in deadlock — the final count leaves
  Luxon on 65/130 seats, one short of 66. (AP; CONFIRMED)
- **Twelve main cards:** 155 drones hit Ukraine · Gaza strikes kill 7 on
  Friday · Germany passes 2027 budget · Lula taps banker as finance chief ·
  Trump backs Iraq crackdown · Russian flotilla turns back · Cult leader
  guilty, 123 dead · Karachi collapse kills 8 · US disables 15th blockade
  ship · Zelenskyy faults Trump on Putin · 8 dead on Canary migrant boat ·
  Pakistan, Turkey back Saudi pact. The cards use the slim prototype's
  card template (region-colour top band, circular number badge, source
  pill and region name in the bottom row); since revision 6 every card
  also carries a small flat-vector illustration on its right side — a
  symbolic scene drawn with Pillow primitives (a drone, explosion
  smoke over a city, a parliament dome, a bank, the White House with
  an oil barrel, a warship convoy, a church at sunset, rubble, a navy
  ship, a skyline with the Ukraine flag, a rescue boat, three pact
  flags with a handshake) — never a portrait of a real person.
- A six-event UTC timeline, a pin map of the 15 stories — drawn at a
  uniform scale from Natural Earth coastline data, so the continents
  keep their true proportions — and a DATE CHECK panel that sets aside
  nine 26 November stories which are not 27 November news. Every map
  pin sits at the true longitude/latitude of its story (audited in
  revision 4: New York, Shanghai, Wellington, Kyiv ×2, Gaza, Berlin,
  Brasilia, Baghdad, Benghazi, Kilifi, Karachi, the Gulf of Oman,
  El Hierro, Islamabad), with nudges of at most 8 px used only to
  separate pins in the Europe/Middle East cluster.
- Revision 4 (28 Nov 2026): the small footer print was removed, the
  three lead illustrations were re-framed whole inside larger art
  boxes, the map pins were audited and corrected, and the page was
  given a higher-contrast, more dramatic broadsheet treatment —
  deeper navy, a gold rule, larger lead type. No story, headline or
  figure changed.
- Revision 5 (28 Nov 2026): the top of the page follows a reference
  masthead the user supplied — a stat box in the top-right corner
  (15 stories, 7 regions, 10 fields; the fields are the slate's ten
  primary topics: markets, elections, war, economy, politics,
  diplomacy, navy, courts, disaster, migration), a one-line
  sub-headline under the date naming the three lead stories, and a
  colour-coded region tab bar under the masthead whose counts are
  the day's real per-region counts (N. America 2, Latin America 1,
  Europe 5, Middle East 3, Africa 1, Asia 2, Oceania 1). Everything
  below the tab bar is the revision 4 page, rebalanced to fit.
- Revision 6 (28 Nov 2026): the front follows a second, richer
  reference the user supplied, replacing the revision 5 top where
  they conflict (the region tab bar is gone). A deep-blue gradient
  masthead with a drawn globe-and-skyline motif carries a yellow
  brand pill, the giant white date in condensed bold, a clock-glyph
  UTC cutoff line and a yellow stat badge (15 stories, 7 regions,
  10 fields). Headlines switch to condensed bold sans — leads at
  34px — for thumbnail legibility, every card 4–15 gains the
  illustration block described above, the map land turns bright
  green under a "GLOBAL COVERAGE" header pill (pins still at the
  revision 4 audited coordinates), and the DATE CHECK items gain
  red x marks. No story, headline or figure changed; four card
  bodies were re-trimmed to the narrower text zone with every fact
  and number preserved.
- Revision 7 (28 Nov 2026): only the masthead and the accent scheme
  change. The date title grows from 50px to 68px condensed bold —
  still one line, still the largest element on the page — and the
  stat badge is compacted to clear its width. Yellow is retired as
  an accent colour: the brand pill, stat badge, masthead rule,
  timeline label, footer and DATE CHECK panel now use a single
  bright cyan (#35C4F0) accent on the deep-blue masthead (the DATE
  CHECK panel moves from cream to pale blue), the big suns in the
  lead art are hue-shifted to warm orange, and the REPORTED pill
  turns burnt orange. No story, headline or figure changed.
- Revision 8 (28 Nov 2026): only the three lead illustrations
  change, replaced with iconic scenes at the user's direction.
  Lead 1 is now the Statue of Liberty (crown and torch whole)
  with a US flag and a bold green rising arrow over Wall Street
  columns; lead 2 is the Shanghai skyline with the Oriental
  Pearl Tower whole beside a pagoda, a red Chinese flag with
  gold stars and a red rising chart line; lead 3 is Wellington's
  Beehive whole with a New Zealand flag, a silver fern, a plain
  ballot box and a kiwi silhouette against a half-navy, half-red
  disc. A pixel diff against revision 7 confirms every changed
  pixel sits inside the three lead art boxes. No story, headline
  or figure changed.
- Revision 9 (28 Nov 2026): only the DATE CHECK panel changes.
  The empty right side of the panel gains a flat calendar visual
  for the day its items belong to: a calendar page with a red
  "NOV" header band and binder rings, a large navy "26" and a
  small "THU" beneath it, and a circled red x badge overlapping
  its bottom-right corner, echoing the x marks beside each item.
  A pixel diff against revision 8 confirms every changed pixel
  sits inside the DATE CHECK panel. No story, headline or figure
  changed.
- Revision 10 (28 Nov 2026): the calendar visual is removed
  again — it read as confusing. The DATE CHECK items now run in
  two columns at a larger 15px (the per-item "(26 Nov)" suffix
  goes; the panel title states the date), the "GLOBAL COVERAGE"
  pill over the map is removed so the continent labels stand
  clear, and the map panel narrows and grows taller so the land
  sits at a more natural proportion, its pins still at their
  audited true coordinates. No story, headline or figure
  changed.
- Revision 11 (28 Nov 2026): the DATE CHECK panel is restyled
  calm and secondary — it is yesterday's news and must not
  compete with today's. The red x marks are gone (small muted
  slate-cyan bullet dots instead), the items grow to 16px, and
  the panel gains a soft slate-blue title band with a small
  clock glyph and the title in navy, a very subtle zebra tint
  on odd rows and a thin column divider. A pixel diff against
  revision 10 confirms every changed pixel sits inside the
  DATE CHECK panel. No story, headline or figure changed.

## Verification

Each numbered story is dated 27 November 2026 UTC and carries a single
combined `SOURCE · STATUS` label. The statuses mean: CONFIRMED — two or
more independent sources, or one strong official source; REPORTED — one
credible outlet, not independently verified. Corrections: none. News
cutoff: 27 Nov 2026, 23:59 UTC. Not yet: Spain votes Sunday 29 Nov;
Taiwan votes Saturday 28 Nov; OPEC+ meets 29 Nov.

## Running it

`main.py` needs only the Python 3.13 standard library and makes no
network calls. It checks `entry.png` (1024×1024 PNG, at most 1 MiB),
copies it into `MAKEFUN_OUTPUT_DIR` (or `/output` when unset), and
confirms the copy matches byte-for-byte with SHA-256:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ni27-out python3 main.py
```
