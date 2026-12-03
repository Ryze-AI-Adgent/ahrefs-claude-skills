# Prompt: ahrefs-content-gap

Attach every file in `input/` (`content-gap.csv`), then send:

```
Here is my Ahrefs Content Gap export for brewcraft.example against three competitors (content-gap.csv). We sell home coffee brewing gear online and write brewing guides; we have no physical shops. Which gaps should we build first? Check everything the file allows.
```

In the recorded runs the skill folder was given to the agent directly, with this line before the request: "The skill to use is in skill/ahrefs-content-gap/: read its SKILL.md and its references fully and follow them. The user's files are in data/. Use only the files in this folder. No one is available to answer questions: state your assumptions and give the full report in your reply. Python is allowed for arithmetic. Reply in English.

User request:"
