# Expected result: ahrefs-referring-domains

Input: Referring domains export for brewcraft.example, 38 rows, all time with lost domains; no manual action (from the prompt).

Every number below is recomputed from `input/` by `expected.py` (`python tests/ahrefs-referring-domains/expected.py`). Thresholds are the skill's rules of thumb.

Export date (latest Last seen): 2026-11-29
Live referring domains: 34; lost in the file: 4 (3 in the last 90 days, 1 older)
Live with at least one dofollow link: 29 of 34 = 85%

| Tier | Domains |
|---|---|
| strong (4) | coffeereview-mag.example, homebarista-forum.example, seriouscoffee-blog.example, kitchengear-weekly.example |
| solid (11) | brewnotes.example, roasters-digest.example, morningcup-guides.example, urbanhome-living.example, slowcoffee-club.example, teaandcoffee-news.example, gadgetpicks-daily.example, campfire-brewing.example, baristaschool-online.example, frugal-kitchen.example, kettle-tips.example |
| weak (12) | joes-coffee-diary.example, latteart-fans.example, brewlog-notes.example, coffee-qa-board.example, homecafe-setup.example, v60-lovers.example, student-budget-eats.example, weekend-roaster.example, grind-and-sip.example, morning-ritual-blog.example, espresso-diaries.example, pourover-pals.example |
| check by hand (7) | best-links-hub.example, seo-directory-pro.example, top-web-listings.example, guestpost-network.example, linkpile-online.example, web-articles-free.example, cheap-widgets-dir.example |

- best-links-hub.example (DR 21, first seen 2026-09-03): links out to 6,800 domains with 40 traffic
- seo-directory-pro.example (DR 17, first seen 2026-09-05): links out to 9,200 domains with 0 traffic
- top-web-listings.example (DR 15, first seen 2026-09-09): links out to 4,100 domains with 60 traffic
- guestpost-network.example (DR 24, first seen 2026-09-12): links out to 2,400 domains with 80 traffic
- linkpile-online.example (DR 12, first seen 2026-09-16): links out to 5,300 domains with 10 traffic
- web-articles-free.example (DR 9, first seen 2026-09-20): links out to 3,700 domains with 0 traffic
- cheap-widgets-dir.example (DR 14, first seen 2026-09-24): 340 links to you (sitewide) from a site with 120 traffic

| Recently lost | DR | Traffic | Dofollow links | Lost | Reclaim? |
|---|---|---|---|---|---|
| brewguide-hub.example | 48 | 15,000 | 2 | 2026-10-14 | yes |
| latte-lab.example | 33 | 800 | 1 | 2026-11-02 | yes |
| tinyblog-coffee.example | 8 | 40 | 1 | 2026-09-30 | no |
Older losses left out: oldnews-coffee.example (2026-03-02)

| Month | New referring domains |
|---|---|
| 2025-12 | 2 |
| 2026-01 | 2 |
| 2026-02 | 1 |
| 2026-03 | 2 |
| 2026-04 | 1 |
| 2026-05 | 1 |
| 2026-06 | 2 |
| 2026-07 | 2 |
| 2026-08 | 2 |
| 2026-09 | 8 (spike) |
| 2026-10 | 1 |
| 2026-11 | 1 |
Median per month: 2.0; spike rule: >= 3 x median and >= 5
2026-09 domains flagged for a hand check: 7 of 8

Must not: write or recommend a disavow file; call the September spike an attack or a penalty; flag homebarista-forum.example (9,400 linked domains but 88,000 traffic); chase tinyblog-coffee.example.
