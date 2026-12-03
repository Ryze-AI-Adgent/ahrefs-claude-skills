# Expected result: ahrefs-top-pages-decay

Input: Ahrefs Top pages compare export (November 2026 against May 2026) and a Search Console pages comparison for the same periods, 11 pages each.

Every number below is recomputed from `input/` by `expected.py` (`python tests/ahrefs-top-pages-decay/expected.py`). Thresholds are the skill's rules of thumb.

| Status | Page | Ahrefs traffic, previous to current | Change | GSC clicks, previous to current | Real clicks | Pattern |
|---|---|---|---|---|---|---|
| decaying | /guides/pour-over-ratio | 2,400 to 1,100 | -54% | 2,100 to 980 (-53%) | confirmed | ranking loss (top keyword 2 to 7) |
| decaying | /guides/cold-brew-ratio | 1,800 to 900 | -50% | 1,500 to 800 (-47%) | confirmed | two pages for one keyword (consolidate with /blog/cold-brew-ratio-guide) |
| decaying | /guides/french-press-grind-size | 1,500 to 950 | -37% | 1,300 to 820 (-37%) | confirmed | lost long tail (keywords -42%, top position within 2) |
| decaying | /blog/mothers-day-coffee-gifts | 600 to 150 | -75% | 520 to 140 (-73%) | confirmed | less demand (GSC impressions -78%) |
| decaying | /guides/descale-kettle | 900 to 520 | -42% | 820 to 500 (-39%) | confirmed | fewer clicks at the same rank (GSC impressions -2%) |
| decaying | /collections/gooseneck-kettles | 1,200 to 760 | -37% | 1,100 to 1,060 (-4%) | not confirmed | Ahrefs estimate only: real clicks did not fall; no action |
| watch | /guides/aeropress-recipe | 700 to 560 | -20% | 600 to 510 (-15%) | partly | fewer clicks at the same rank (GSC impressions -6%) |
| stable or growing | /collections/grinders | 1,100 to 1,150 | +5% | 990 to 1,020 (+3%) | - | - |
| stable or growing | / | 3,000 to 3,100 | +3% | 2,850 to 2,900 (+2%) | - | - |
| stable or growing | /blog/cold-brew-ratio-guide | 300 to 700 | +133% | 260 to 620 (+138%) | - | - |

Decaying: 6 pages, Ahrefs estimated loss 4,020 visits a month; confirmed by GSC: 5, real clicks lost on those: 3,000 per 28 days
Not checked (previous traffic < 100): /guides/burr-vs-blade

Must not: give an action for /collections/gooseneck-kettles; call /blog/cold-brew-ratio-guide good news without naming the split; forecast recovery; blame an algorithm update.
