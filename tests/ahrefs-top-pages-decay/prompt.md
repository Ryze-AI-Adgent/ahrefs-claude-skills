# Prompt: ahrefs-top-pages-decay

Attach every file in `input/` (`top-pages-compare.csv`, `gsc-pages-compare.csv`), then send:

```
Ahrefs Top pages export in compare mode (November 2026 against May 2026) and a Search Console pages export comparing the same periods are attached (top-pages-compare.csv, gsc-pages-compare.csv). Site: brewcraft.example. No migration or redesign in between. Which pages are losing traffic and what should we do? Check everything the files allow.
```

In the recorded runs the skill folder was given to the agent directly, with this line before the request: "The skill to use is in skill/ahrefs-top-pages-decay/: read its SKILL.md and its references fully and follow them. The user's files are in data/. Use only the files in this folder. No one is available to answer questions: state your assumptions and give the full report in your reply. Python is allowed for arithmetic. Reply in English.

User request:"
