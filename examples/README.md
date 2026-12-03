# Examples

The sample uses fictional data for brewcraft.example, a coffee equipment shop, and its competitors. The exports contain no real Ahrefs account or site data.

| Skill | Request | Sample exports | Real answer |
|---|---|---|---|
| `ahrefs-content-gap` | "Which gaps should we build first?" ([full prompt](../tests/ahrefs-content-gap/prompt.md)) | [content-gap.csv](data/content-gap.csv) | [real-run-content-gap.md](real-run-content-gap.md) |
| `ahrefs-keyword-triage` | "Which of these keywords should we target?" ([full prompt](../tests/ahrefs-keyword-triage/prompt.md)) | [keywords-explorer.csv](data/keywords-explorer.csv) | [real-run-keyword-triage.md](real-run-keyword-triage.md) |
| `ahrefs-referring-domains` | "Review my backlink profile: is anything bad, and what should I do?" ([full prompt](../tests/ahrefs-referring-domains/prompt.md)) | [referring-domains.csv](data/referring-domains.csv) | [real-run-referring-domains.md](real-run-referring-domains.md) |
| `ahrefs-top-pages-decay` | "Which pages are losing traffic and what should we do?" ([full prompt](../tests/ahrefs-top-pages-decay/prompt.md)) | [top-pages-compare.csv](data/top-pages/top-pages-compare.csv), [gsc-pages-compare.csv](data/top-pages/gsc-pages-compare.csv) | [real-run-top-pages-decay.md](real-run-top-pages-decay.md) |

Codex ran each final skill on these files on December 1, 2026. A local Python script calculated the figures. The test notes compare each run with the reference result in `tests/<skill>/expected.md`. The test folders record these runs and the earlier Claude Code runs.
