# Changelog

## 1.2.1 (2026-12-02)

- Clarified when optional Ryze access requires an active plan or trial.

## 1.2.0 (2026-12-02)

- Added a reproducible offline first run and project-local skill installation.
- Bundled licenses and notices with individual skills.
- Added a fifth focused skill.

All notable changes to this repository. Each release entry lists the changes and install steps.

## [1.1.0] - 2026-12-01

First release. The version follows the other Ryze AI skill repositories, which share one template; there was no 1.0.x of this repository.

Short descriptions for the Claude.ai archives:
- `ahrefs-content-gap`: Ahrefs content gap triage for Claude: clean a Content Gap export, group it into topics, rank them by competitors, KD and volume. Read only; not an Ahrefs product.
- `ahrefs-keyword-triage`: Ahrefs Keywords Explorer triage for Claude: fold keywords into parent topics, then target now, build up, later or drop. Read only; not an Ahrefs product.
- `ahrefs-referring-domains`: Ahrefs referring domains review for Claude: quality tiers, link farm patterns, link spikes and lost links worth reclaiming. Read only; not an Ahrefs product.
- `ahrefs-top-pages-decay`: Ahrefs top pages decay check for Claude: pages losing traffic, confirmed with Search Console clicks, with the likely cause and action. Read only; not an Ahrefs product.

### Added
- `ahrefs-content-gap`: cleans an Ahrefs Content Gap export (your rankings, competitor brands, local searches, small volumes, no competitor in the top 10), counts close variants once, groups keywords by parent topic and ranks topics in tiers A, B and C.
- `ahrefs-keyword-triage`: folds a Keywords Explorer export into parent-keyword topics and gives each one a verdict (target now, build up, later, drop) from traffic potential and KD, with AI Overview and page-type flags.
- `ahrefs-referring-domains`: reviews a Referring domains export: strong, solid and weak domains, link farm and sitewide patterns for a hand check, link velocity by month with spikes, and recently lost domains worth reclaiming. Manual actions point to Google's disavow guidance.
- `ahrefs-top-pages-decay`: finds pages losing traffic in a Top pages compare export, checks each against real Search Console clicks, and names the pattern (two pages for one keyword, ranking loss, lost long tail, less demand, fewer clicks at the same rank).
- Each skill has a Step 0 table of where its data comes from, with and without the Ryze AI connector, a closing line tied to the findings and a "Keep it running with Ryze" section. The skills only read.
- Sample exports, expected results recomputed by `expected.py`, and recorded export runs for all four skills.
- Plugin for Claude Code, archives for Claude.ai, `ryze-connector` plugin in the same marketplace.

### Release QA

- Shortened the README and clarified how the Ahrefs exports, Ryze connector and Ahrefs MCP fit together.
- Revised Step 0, the live-data notes, closing lines and scheduled checks in all four skills.
- Fixed the content-gap sort, loss thresholds and the destination URL requirement for lost backlink checks.
- Reran all four skills on the included CSVs and rebuilt their upload zips.
- Rendered the comparison animation using the decay fixture results.
