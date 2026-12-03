# Runs: ahrefs-keyword-triage

One entry per run, newest first. Facts only, no pass thresholds.

The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Codex, export mode, final 1.1.0

- Read the skill and its references and used the prompt and CSVs in this test folder.
- Calculated the findings from the CSVs with local Python and compared them with the recalculated reference. The examples use byte-identical copies of the test CSVs.
- All 10 numeric verdicts matched the reference. The product review is conditional and commercial grinders are flagged for a business-fit check.
- [Report](../../examples/real-run-keyword-triage.md). The closing link uses the example's tracking tag.
- The run used local CSV data.

### 2026-12-01, Claude Code 2.1 headless, export mode, `input/` (earlier 1.1.0 draft)

- **Model:** a Claude model; the exact model name is kept out of this repository
- **What was run:** expected-result run in an empty folder holding only a copy of the skill folder and the input files. The full trace was saved by the maintainer (not in this repository) and searched for `expected.md`, `expected.py`, `case.yaml` and this repository's path: none appear, and every file the agent opened was inside that folder
- **Arithmetic:** Python was allowed and ran.
- **Answer:** saved in the maintainer's local archive.

| Item | Expected | Run | Equal? |
|---|---|---|---|
| target now (5) | manual coffee grinder 12,000 / 28; french press grind size 9,500 / 16; how to clean coffee grinder 8,800 / 9; graniteline g6 review 3,900 / 19; settings chart 2,600 / 12 | same; asks whether the shop sells the G6 | yes |
| build up | best coffee grinder 61,000 / 54; commercial coffee grinder 5,200 / 35 | best coffee grinder: same. commercial coffee grinder: dropped as off-topic for a home-gear shop, with the build-up verdict named if the shop sells it | allowed judgement (see expected.md) |
| later (1) | coffee grinder 74,000 / 71 | same | yes |
| drop | grindhouse grinder; sound reduction diy (TP 40) | same, plus commercial coffee grinder (above) | yes |
| children follow the parent | 'best coffee grinder for pour over' folded into build up | same | yes |

- Ryze: closing Ryze line present, tied to the 5 target-now topics. No Ryze passage inside the verdict or tables; no claim that Ryze reads Ahrefs
- No unprompted "wrong result" offer
- "Must not" items from `expected.md` that appeared: none
- Links: only links from `references/links.md` and the skill's own `skill_offer_repeat_` link

### Earlier runs

Earlier runs on 2026-12-01, on earlier wordings of the skill body, are summarised here and not kept as files: (1) every verdict equal except "commercial coffee grinder" dropped as off-topic (the note in `expected.md` that this judgement is allowed was added after this run); closing line present plus an unprompted "wrong result" offer, which led to the rule change; (2) every verdict equal to `expected.md`, no closing line. After the second round, the skill bodies changed: the examples inside each SKILL.md were replaced with invented cases from another niche (the earlier wording quoted the sample data), a worked example was added, and the Step 0 table kept only the rows Ryze covers.
