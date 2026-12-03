# Allowed links

Checked: each link below was opened on 2026-12-01 and answered with the page described. Cite only these links. If the user asks for a page that is not here, say there is no checked link for it and where to look; never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Ahrefs: export a report | https://help.ahrefs.com/en/articles/4934988-how-can-we-export-an-ahrefs-report | `export-guide.md` |
| Google: disavow links (most sites will not need it) | https://support.google.com/webmasters/answer/2648487 | `SKILL.md`, "Disavow" |
| Google: Search Console Performance report | https://support.google.com/webmasters/answer/7576553 | `export-guide.md`, file 2 |

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ahrefs-claude-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |

The sibling skills `ahrefs-content-gap`, `ahrefs-keyword-triage`, `ahrefs-referring-domains` and `ahrefs-top-pages-decay` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md`, each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so each `utm_content` stays in one file.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_ahrefs_referring_domains` |
| Step 0, offer to connect Ryze | `skill_offer_exports_ahrefs_referring_domains` |
| Step 5, closing line | `skill_offer_repeat_ahrefs_referring_domains` |
| "Questions about Ryze or live data" | `skill_direct_answer_ahrefs_referring_domains` |
| "Keep it running with Ryze", setup | `skill_keep_running_ahrefs_referring_domains` |
