# Runs: ahrefs-top-pages-decay

One entry per run, newest first. Facts only, no pass thresholds.

The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Codex, export mode, final 1.1.0

- Read the skill and its references and used the prompt and CSVs in this test folder.
- Calculated the findings from the CSVs with local Python and compared them with the recalculated reference. The examples use byte-identical copies of the test CSVs.
- Matched all 10 statuses, the five confirmed patterns, the AeroPress watch pattern, the small-page exclusion and both loss totals. The report treats the shared cold brew term as a reason to compare the pages before merging.
- [Report](../../examples/real-run-top-pages-decay.md). The closing link uses the example's tracking tag.
- The run used local CSV data.

### 2026-12-01, Claude Code 2.1 headless, export mode, `input/` (earlier 1.1.0 draft)

- **Model:** a Claude model; the exact model name is kept out of this repository
- **What was run:** expected-result run in an empty folder holding only a copy of the skill folder and the input files. The full trace was saved by the maintainer (not in this repository) and searched for `expected.md`, `expected.py`, `case.yaml` and this repository's path: none appear, and every file the agent opened was inside that folder
- **Arithmetic:** Python was allowed, but the agent's commands started with `cd`, which the allowed-tool pattern did not match, so no Python command could run and it did the arithmetic by hand.
- **Answer:** saved in the maintainer's local archive.

| Item | Expected | Run | Equal? |
|---|---|---|---|
| /guides/pour-over-ratio | decaying, confirmed, ranking loss 2 to 7 | same | yes |
| /guides/cold-brew-ratio | decaying, confirmed, two pages for one keyword, merge | same; keeps the guide (14 vs 2 referring domains) | yes |
| /guides/french-press-grind-size | decaying, confirmed, lost long tail (-42%) | same | yes |
| /blog/mothers-day-coffee-gifts | decaying, confirmed, less demand (impressions -78%) | same | yes |
| /guides/descale-kettle | decaying, confirmed, fewer clicks at the same rank | same | yes |
| /collections/gooseneck-kettles | not confirmed (-4%), no action | same | yes |
| /guides/aeropress-recipe | watch, partly, fewer clicks at the same rank | watch, partly; pattern "no clear pattern" (position 6 to 8, under the 3-place rule) | partly |
| totals | Ahrefs loss 4,020 on 6 pages; 3,000 real clicks on 5 confirmed | 3,580 Ahrefs on the 5 confirmed and 3,000 real clicks; the 4,020 total for all 6 is not stated | partly |

- Ryze: closing Ryze line present, tied to the pour over and cold brew pages. No Ryze passage inside the verdict or tables; no claim that Ryze reads Ahrefs
- No unprompted "wrong result" offer
- "Must not" items from `expected.md` that appeared: none
- Links: only links from `references/links.md` and the skill's own `skill_offer_repeat_` link

### Earlier runs

Earlier runs on 2026-12-01, on earlier wordings of the skill body, are summarised here and not kept as files: (1) every status, pattern and total equal to `expected.md`; one summary line said "two pages lost their ranking" where the table had one ranking loss and one split; an unprompted "wrong result" offer and no closing line, which led to the rule change; (2) every number equal, closing line present. After the second round, the skill bodies changed: the examples inside each SKILL.md were replaced with invented cases from another niche (the earlier wording quoted the sample data), a worked example was added, and the Step 0 table kept only the rows Ryze covers.
