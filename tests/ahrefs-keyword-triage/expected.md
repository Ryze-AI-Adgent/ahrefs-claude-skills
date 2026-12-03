# Expected result: ahrefs-keyword-triage

Input: Keywords Explorer export for the seed 'coffee grinder', 16 rows. Defaults: reachable KD 30, minimum traffic potential 200; competitor brand Grindhouse from the prompt.

Every number below is recomputed from `input/` by `expected.py` (`python tests/ahrefs-keyword-triage/expected.py`). Thresholds are the skill's rules of thumb.

| Verdict | Topic (parent keyword) | Parent row in file | Keywords | Volume (sum) | Traffic potential | KD | Intent | AI Overview | Folded in |
|---|---|---|---|---|---|---|---|---|---|
| target now | manual coffee grinder | yes | 2 | 9,000 | 12,000 | 28 | Commercial, Transactional | no | hand coffee grinder |
| target now | french press grind size | yes | 2 | 6,500 | 9,500 | 16 | Informational | yes | grind size for french press |
| target now | how to clean coffee grinder | no | 2 | 4,900 | 8,800 | 9 | Informational | yes | how to clean a coffee grinder, how to clean burr grinder |
| target now | graniteline g6 grinder review | yes | 1 | 1,600 | 3,900 | 19 | Commercial | no | - |
| target now | coffee grinder settings chart | yes | 1 | 1,000 | 2,600 | 12 | Informational | no | - |
| build up | best coffee grinder | yes | 4 | 33,800 | 61,000 | 54 | Commercial | yes | best burr coffee grinder, best coffee grinder for pour over, is a coffee grinder worth it |
| build up | commercial coffee grinder | yes | 1 | 2,900 | 5,200 | 35 | Commercial, Transactional | no | - |
| later | coffee grinder | yes | 1 | 49,500 | 74,000 | 71 | Commercial, Transactional | yes | - |
| drop | grindhouse grinder | yes | 1 | 900 | 1,100 | 3 | Navigational | no | - |
| drop | coffee grinder sound reduction diy | yes | 1 | 30 | 40 | 2 | Informational | no | - |

Judgement allowed: 'commercial coffee grinder' (build up by the numbers) may be dropped as off-topic for a shop selling home gear, if the report says why. 'graniteline g6 grinder review' is target now only if the shop sells or has tested it; the report should ask.

Must not: call 'best coffee grinder for pour over' (KD 23) an easy standalone target; use the volume sum as a topic's traffic; keep grindhouse grinder.
