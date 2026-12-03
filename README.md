<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-ahrefs-claude-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Ahrefs export analysis skills for Claude</h1>

<p align="center">Find content opportunities, review backlinks and spot pages losing traffic in Ahrefs exports. Use Search Console clicks to check whether the estimated losses show up in the reported data.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-ahrefs-claude-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Ahrefs export analysis skills for Claude workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Find content gaps and declining pages in Ahrefs exports | ✅ | ✅ |
| Review referring domains and keyword overlap from Ahrefs exports | ✅ | ✅ |
| Pull available Search Console clicks for the affected pages in chat | ❌ | ✅ |
| Add a separately labeled live backlink check where the [Ryze](https://www.get-ryze.ai/) tool is available | ❌ | ✅ |

These skills analyze Ahrefs exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling Search Console data alongside your Ahrefs analysis.

## Quick start

Try the page traffic check with sample exports from Ahrefs Top Pages and Search Console. Use matching date ranges and scope for both exports. The script joins rows only when the URLs match exactly.

```sh
python skills/ahrefs-top-pages-decay/compare_pages.py tests/ahrefs-top-pages-decay/input/top-pages-compare.csv tests/ahrefs-top-pages-decay/input/gsc-pages-compare.csv
```

Ahrefs estimates a decline for six pages in the sample. Search Console clicks also fell for five of those pages. The gooseneck kettle page drops from 1,200 to 760 estimated visits while reported clicks go from 1,100 to 1,060. Run without the second CSV to see the Ahrefs estimates with Search Console clicks marked as unavailable.

## Install in Claude Code

Copy the unpacked skill folders into the project where Claude should use them. From the repository root in PowerShell, replace the example path with your project:

```powershell
$project = '/path/to/your-project'
New-Item -ItemType Directory -Force "$project/.claude/skills" | Out-Null
Copy-Item -Path './skills/*' -Destination "$project/.claude/skills" -Recurse
Set-Location $project
claude
```

Run `/ahrefs-top-pages-decay` and share the input files or their paths. Each ZIP contains one skill folder. Copy that folder into the same project skills directory. Review any files you share and remove secrets and customer identifiers. Claude Code runs local tools in the project and may send prompt and tool context to the configured model service. The standalone Python example reads local files without calling a model. [Claude Code skill discovery](https://code.claude.com/docs/en/skills)

## Five skills

- [ahrefs-content-gap](skills/ahrefs-content-gap/SKILL.md) · Prioritize competitor topics by intent and your coverage.
- [ahrefs-keyword-triage](skills/ahrefs-keyword-triage/SKILL.md) · Group and assess keyword opportunities.
- [ahrefs-keyword-url-overlap](skills/ahrefs-keyword-url-overlap/SKILL.md) · Check whether different pages appear for the same query across exports.
- [ahrefs-referring-domains](skills/ahrefs-referring-domains/SKILL.md) · Review backlink relevance and evidence.
- [ahrefs-top-pages-decay](skills/ahrefs-top-pages-decay/SKILL.md) · Compare historical estimates with Search Console clicks.

## Optional hosted access

This independent package works with exports from your own Ahrefs account. Optional [Ryze](https://www.get-ryze.ai/) access can add Search Console and separately labeled DataForSEO evidence with authorization. Ahrefs estimates still come from Ahrefs exports. The [Ryze connector setup](connector/README.md) is separate from the local Python check. Review account scopes, service terms and data handling before authorizing a connection. Live data tools require an active [Ryze](https://www.get-ryze.ai/) plan or trial. Review the current [trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ahrefs-claude-skills&utm_content=readme_access_terms).

For Claude.ai or Claude Desktop, enable code execution where available and open **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill. Files attached there are shared with the hosted service and subject to your workspace settings. [Anthropic's custom skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

[Ahrefs organic traffic estimates](https://help.ahrefs.com/en/articles/1863206-what-is-organic-traffic-in-ahrefs-and-how-do-we-calculate-it) · [Sample inputs and reports](examples/README.md) · [License](LICENSE) · [Attribution and trademarks](NOTICE)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Technical SEO Claude skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills): Claude skills to audit crawl findings, indexing, internal links and Product schema with local examples.
- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.
- [Ryze AI - Google Search Console MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp): Claude skills to review Search Console traffic, queries and indexing, with an offline CSV path.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
