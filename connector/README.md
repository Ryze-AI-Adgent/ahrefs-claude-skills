# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. It stores the server address for Claude Code.

Ryze AI connects Claude to Google Search Console, Google Analytics 4, ad platforms and Shopify, and gives keyword volumes, SERP results, backlinks and competitor keywords through DataForSEO. The Ahrefs skills in this repository take Ahrefs numbers only from your exports. Use it to add Search Console clicks and impressions and check a second SEO index through DataForSEO. Available tools depend on the platforms connected in the workspaces you select.

## Install

Add this repository's marketplace, then enter this command at the Claude Code prompt:

```
/plugin install ryze-connector@ahrefs-claude-skills
```

Claude.ai and Claude Desktop use a custom connector instead (Customize > Connectors > Add custom connector, same URL); the steps are in the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ahrefs-claude-skills&utm_content=connector_readme_claude).

Start a new chat after connecting. If you add another platform in Ryze later, remove and re-add the connector, then start a new chat to load the new tools.

## Permissions

Ryze splits its tools into read-only tools and write or delete tools. The Ahrefs skills only read: they never change your site, your Search Console property or any account. Keep tool approval on in your agent; in Claude, set the write and delete tools to Needs approval ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-ahrefs-claude-skills&utm_content=connector_readme_permissions)). Disconnecting removes access to every workspace at once.

To remove the plugin: `/plugin uninstall ryze-connector@ahrefs-claude-skills`.
