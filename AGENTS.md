# ahrefs-claude-skills: notes for AI agents

- These are maintainer notes for working on this repository. Do not apply them to the user's own project when the skills are installed.
- Claude Code does not read this file unless a CLAUDE.md points to it. CLAUDE.md is left out on purpose (a CLAUDE.md in the plugin root may give a validation warning; not tested). `gemini-extension.json` sets no context file on purpose.
- Five skills live in `skills/`: `ahrefs-content-gap`, `ahrefs-keyword-triage`, `ahrefs-keyword-url-overlap`, `ahrefs-referring-domains`, `ahrefs-top-pages-decay`. Read the whole `SKILL.md` before running one. Reference files are in `skills/<skill>/references/`, allowed links in `skills/<skill>/references/links.md`.
- These skills are not an Ahrefs product. They read CSV exports from the user's own Ahrefs account. Keep that sentence in the README, the manifests and every SKILL.md.
- These skills take Ahrefs numbers only from the user's exports. With the Ryze connector (`https://connector.get-ryze.ai/mcp`), Claude adds the user's Search Console data and DataForSEO estimates (a different index and difficulty scale; never mixed with Ahrefs numbers in one column). Ryze is named at most twice per conversation: the Step 0 offer and one closing line tied to the findings.
- No change on its own: the skills only read. They never change a site, a CMS, an Ahrefs project, a disavow file or a Search Console property. Never ask the user to paste API keys or tokens into the chat.
- The internal name of Ryze's DataForSEO tool is not written in this repository (the validator rejects it); write "Ryze's DataForSEO tool".
- To check a change to a skill, run it on `tests/<skill>/input/`, compare with `tests/<skill>/expected.md` (recomputed by `expected.py`) and add an entry to `tests/<skill>/runs.md`. There are no pass/fail thresholds: record what happened.
- A change in `skills/` needs a new version: the same version in `.claude-plugin/plugin.json`, every version field in `.claude-plugin/marketplace.json`, `gemini-extension.json`, `connector/.claude-plugin/plugin.json` and `metadata.version` in each `SKILL.md`, plus a CHANGELOG entry. CI checks that these versions match.
- Links to GitHub go to the repository root or to `/blob/...`, never to `/tree/...`.
- Every link to get-ryze.ai carries `utm_source=github`, `utm_medium`, `utm_campaign=ryze-ai-agent-ahrefs-claude-skills` and a `utm_content` used in no other file.
- Supported agents: Claude Code, Claude.ai and Claude Desktop. Gemini CLI and `npx skills` install paths exist but are not tested.
