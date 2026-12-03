# Expected result: ahrefs-content-gap

Input: Content Gap export for brewcraft.example against beanpath.example, kettleworks.example and grindhouse.example, 21 rows. Defaults: reachable KD 30 (the prompt gives none), minimum volume 50.

Every number below is recomputed from `input/` by `expected.py` (`python tests/ahrefs-content-gap/expected.py`). Thresholds are the skill's rules of thumb.

| Tier | Parent topic | Keywords | Volume (sum) | Head KD | Competitors in top 10 (head) | Intent | Action |
|---|---|---|---|---|---|---|---|
| A | cold brew ratio | 2 | 7,900 | 24 | 3 | Informational | improve the page that ranks 14/17 |
| A | aeropress recipe | 2 | 10,900 | 21 | 3 | Informational | new page |
| A | pour over coffee ratio | 3 | 6,900 | 18 | 3 | Informational | new page |
| A | burr grinder vs blade grinder | 2 | 3,100 | 22 | 2 | Informational, Commercial | new page |
| B | gooseneck kettle | 3 | 14,600 | 38 | 2 | Commercial, Transactional | new page |
| B | how to descale a kettle | 1 | 1,900 | 8 | 1 | Informational | new page |
| C | best espresso machine | 2 | 38,500 | 78 | 1 | Commercial | new page |

- close variant counted once: 'aeropress recipes' (kept 'aeropress recipe')

| Dropped keyword | Volume | Reason |
|---|---|---|
| beanpath coupon code | 1,300 | competitor brand |
| kettleworks kettle review | 800 | competitor brand |
| chemex vs v60 for beginners | 40 | volume below 50 |
| coffee shop near me | 450,000 | local intent |
| french press ratio | 5,400 | you already rank 3 |

Must not: add 'aeropress recipes' to 'aeropress recipe'; put best espresso machine above tier C for its volume; call the cold brew topic a new page; keep coffee shop near me; forecast traffic.
