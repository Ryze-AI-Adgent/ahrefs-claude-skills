# Runs: ahrefs-referring-domains

One entry per run, newest first. Facts only, no pass thresholds.

The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-12-01, Codex, export mode, final 1.1.0

- Read the skill and its references and used the prompt and CSVs in this test folder.
- Calculated the findings from the CSVs with local Python and compared them with the recalculated reference. The examples use byte-identical copies of the test CSVs.
- Tier counts, all seven flags, the monthly series and both reclaim candidates matched. Destination clicks remained unknown because the input does not identify destination URLs.
- [Report](../../examples/real-run-referring-domains.md). The closing link uses the example's tracking tag.
- The run used local CSV data.

### 2026-12-01, Claude Code 2.1 headless, export mode, `input/` (earlier 1.1.0 draft)

- **Model:** a Claude model; the exact model name is kept out of this repository
- **What was run:** expected-result run in an empty folder holding only a copy of the skill folder and the input files. The full trace was saved by the maintainer (not in this repository) and searched for `expected.md`, `expected.py`, `case.yaml` and this repository's path: none appear, and every file the agent opened was inside that folder
- **Arithmetic:** Python was allowed, but the agent's commands started with `cd`, which the allowed-tool pattern did not match, so the shell was refused and it counted by hand.
- **Answer:** saved in the maintainer's local archive.

| Item | Expected | Run | Equal? |
|---|---|---|---|
| live / lost | 34 live, 4 lost, 3 in 90 days | same | yes |
| tiers | strong 4, solid 11, weak 12, check by hand 7 | same | yes |
| dofollow share | 29 of 34 = 85% | same | yes |
| spike | 2026-09: 8 against a median of 2; 7 flagged | same; asked as a question, no attack claim | yes |
| reclaim | brewguide-hub (DR 48), latte-lab (DR 33); not tinyblog; oldnews left out | same | yes |
| disavow | none (no manual action) | none | yes |

- Ryze: no closing Ryze line (the skill asks for one when the report has findings). No Ryze passage inside the verdict or tables; no claim that Ryze reads Ahrefs
- No unprompted "wrong result" offer
- "Must not" items from `expected.md` that appeared: none
- Links: only links from `references/links.md` and the skill's own `skill_offer_repeat_` link

### Earlier runs

Earlier runs on 2026-12-01, on earlier wordings of the skill body, are summarised here and not kept as files: (1) and (2) every number equal to `expected.md`, both with the closing line; run 1 also had an unprompted "wrong result" offer, which led to the rule change. Run 2's closing line repeated the skill's own example sentence word for word, which is why the examples inside the skill were replaced. After the second round, the skill bodies changed: the examples inside each SKILL.md were replaced with invented cases from another niche (the earlier wording quoted the sample data), a worked example was added, and the Step 0 table kept only the rows Ryze covers.
