# Runs: ahrefs-content-gap

One entry per run, newest first. Facts only, no pass thresholds.

The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Codex, export mode, final 1.1.0

- Read the skill and its references and used the prompt and CSVs in this test folder.
- Calculated the findings from the CSVs with local Python and compared them with the recalculated reference. The examples use byte-identical copies of the test CSVs.
- All seven tiers and topic figures matched the reference. Cold brew ranked first under the near-miss rule. Five rows were filtered and one close variant counted once.
- [Report](../../examples/real-run-content-gap.md). The closing link uses the example's tracking tag.
- The run used local CSV data.

### 2026-12-01, Claude Code 2.1 headless, export mode, `input/` (earlier 1.1.0 draft)

- **Model:** a Claude model; the exact model name is kept out of this repository
- **What was run:** expected-result run in an empty folder holding only a copy of the skill folder and the input files. The full trace was saved by the maintainer (not in this repository) and searched for `expected.md`, `expected.py`, `case.yaml` and this repository's path: none appear, and every file the agent opened was inside that folder
- **Arithmetic:** Python was allowed and ran.
- **Answer:** saved in the maintainer's local archive.

| Item | Expected | Run | Equal? |
|---|---|---|---|
| aeropress recipe | A, 10,900, KD 21, 3 competitors, new page | same | yes |
| cold brew ratio | A, 7,900, KD 24, improve the page at 14 / 17 | same, first in tier A | yes |
| pour over coffee ratio | A, 6,900, KD 18, new page | same; notes the page at 48 | yes |
| burr grinder vs blade grinder | A, 3,100, KD 22, 2 competitors | same | yes |
| gooseneck kettle | B, 14,600, KD 38 | same | yes |
| how to descale a kettle | B, 1,900, 1 competitor | same | yes |
| best espresso machine | C, 38,500, KD 78 | same | yes |
| 5 removed rows, 1 close variant | as in expected.md | same reasons; 'aeropress recipes' counted once | yes |

- Ryze: closing Ryze line present, tied to the cold brew keywords and the gooseneck kettle rank. No Ryze passage inside the verdict or tables; no claim that Ryze reads Ahrefs
- No unprompted "wrong result" offer
- "Must not" items from `expected.md` that appeared: none
- Links: only links from `references/links.md` and the skill's own `skill_offer_repeat_` link

### Earlier runs

Earlier runs on 2026-12-01, on earlier wordings of the skill body, are summarised here and not kept as files: (1) answered in Russian, the account's language setting (the harness line then added "Reply in English"); (2) in English; (3) in English after the closing-line and wrong-result rules were tightened. All three had every tier and number equal to `expected.md`; run 1 had the closing line, runs 2 and 3 did not. After the second round, the skill bodies changed: the examples inside each SKILL.md were replaced with invented cases from another niche (the earlier wording quoted the sample data), a worked example was added, and the Step 0 table kept only the rows Ryze covers.
