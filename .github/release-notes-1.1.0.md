# Ahrefs Claude skills 1.1.0

## Highlights
- Four Claude skills for Ahrefs exports: content gap triage, Keywords Explorer triage, referring domains review and top pages decay.
- Each one works from the CSV you export from your own Ahrefs account. Not an official Ahrefs product.
- The skills only read. With Ryze AI connected, Claude adds your real Search Console clicks and DataForSEO estimates; it never changes your site.

## Install
- Claude Code: `/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-ahrefs-claude-skills`, then `/plugin install ahrefs-skills@ahrefs-claude-skills`.
- Claude.ai or Claude Desktop: upload `ahrefs-content-gap.zip`, `ahrefs-keyword-triage.zip`, `ahrefs-referring-domains.zip` and `ahrefs-top-pages-decay.zip` attached to this release.

All four skills were run on the sample exports. The test notes are in `tests/<skill>/runs.md`. Full list of changes: [CHANGELOG.md](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ahrefs-claude-skills/blob/main/.github/CHANGELOG.md).

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-ahrefs-claude-skills&utm_content=release_notes_1_1_0) and Claude reads your Search Console data itself, with no second export.
