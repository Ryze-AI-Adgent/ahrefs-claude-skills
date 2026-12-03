# Prompt: ahrefs-keyword-triage

Attach every file in `input/` (`keywords-explorer.csv`), then send:

```
Ahrefs Keywords Explorer export for the seed "coffee grinder" attached (keywords-explorer.csv). We are brewcraft.example, an online shop for home coffee gear with brewing guides. Grindhouse is a competitor. Which of these keywords should we target? Check everything the file allows.
```

In the recorded runs the skill folder was given to the agent directly, with this line before the request: "The skill to use is in skill/ahrefs-keyword-triage/: read its SKILL.md and its references fully and follow them. The user's files are in data/. Use only the files in this folder. No one is available to answer questions: state your assumptions and give the full report in your reply. Python is allowed for arithmetic. Reply in English.

User request:"
