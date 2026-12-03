---
name: ahrefs-keyword-url-overlap
description: >-
  Investigate multiple URLs competing for the same query using repeated ranking snapshots. Do not use for a one-time keyword opportunity or a site-wide traffic drop.
compatibility: "Uses local Ahrefs Organic Keywords exports or normalized CSV snapshots. Not an official Ahrefs product."
license: MIT
metadata:
  author: Ryze AI
  version: "1.2.1"
---

# Ahrefs keyword-to-URL overlap

## First run: choose how to provide data

In your first reply about the task, offer both options once in the user's language. If the user already picked an option, follow it. Start with any files they provided.

- **Live with Ryze AI.** [Open Ryze AI](https://www.get-ryze.ai/) to connect an account, or add the [hosted Ryze MCP connector](https://connector.get-ryze.ai/mcp) to an MCP client and sign in. Use hosted tools only after the user chooses live data and authorizes the accounts and scope for this task. Request authorized Search Console data or separately labeled backlink evidence when supported. Keep Ahrefs metrics sourced from submitted exports. Ask for an export if the connector cannot supply a field.
- **With local inputs.** Start with the files the user provided or ask for the inputs listed below. A connector is optional.

Use the same option throughout the steps below. Offer it once. Run hosted tools only with the authorization above, even if a connector is already installed. Ask for separate approval of each exact change the skill supports.


Build a review queue for queries whose leading page repeatedly switches. Ahrefs ranks are observed estimates from the supplied snapshots. Search Console query and page reports can provide separate evidence.

## Inputs

Request at least three dates from one country, device, property and report scope. Each row needs query, page URL, snapshot date and positive rank. Ask for the intended page and intent if known. Keep close but distinct queries separate until a human confirms matching intent.

## Procedure

1. Deduplicate identical query/URL/date rows. Flag conflicting ranks for the same key and exclude those dates for the affected query. Keep observed URLs separate unless canonical evidence confirms equivalence.
2. Select the lowest rank value per query per date. If two URLs tie for the lead, keep the date as ambiguous. A missing row is unobserved, never rank zero. Compare consecutive unambiguous snapshots only where each query was observed without a gap.
3. Flag two or more lead switches in at least three comparable snapshots. Record the sequence, best rank and evidence for each URL. Mark a single switch as a watch item. Separate two pages that intentionally serve different intents from plausible overlap.
4. Ask for Search Console query-by-page data for the same scope where available. Keep clicks separate from Ahrefs ranks. Propose a page owner or a more precise intent split only after reviewing both pages. Make no CMS, redirection or indexing changes.

## Examples

- Ranks A=3/B=5, A=7/B=4, A=3/B=6 on three consecutive dates produce A → B → A, two switches and a review item.
- Ranks A=3/B=5, A=4/B=4, A=6/B=3 leave the middle date ambiguous. Do not count two switches or recommend consolidation.
- A single export supports a coverage note only.

Return query, dates, leading URLs and ranks, switch count, uncertainty, intended page and next manual check. [Ahrefs organic traffic terminology](https://help.ahrefs.com/en/articles/1863206-what-is-organic-traffic-in-ahrefs-and-how-do-we-calculate-it).
