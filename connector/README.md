# Ryze AI connector

This plugin connects Claude Code to the Ryze AI MCP server at `https://connector.get-ryze.ai/mcp`.

Ask Claude about your connected Search Console, Google Analytics, and ad accounts. Ryze supports more than 50 integrations. Claude sees tools for the platforms in the workspaces you select.

## Install

After adding this repository's marketplace, run the following command at the Claude Code prompt.

```
/plugin install ryze-connector@seo-skills
```

In Claude.ai or Claude Desktop, add the same URL under **Customize → Connectors → Add custom connector**. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-seo-skills&utm_content=connector_readme_claude)

Start a new chat after connecting. If you connect another platform in Ryze later, remove the connector, add it again and start a new chat, so the new tools show up.

## Permissions

Set write and delete tools to **Needs approval**. The SEO skills can submit a sitemap or, in an agreed audit test, lower the bid for one Google Ads keyword or pause it. Each change needs your confirmation in chat. Keyword research is read-only. [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-seo-skills&utm_content=connector_readme_permissions)

To remove the plugin: `/plugin uninstall ryze-connector@seo-skills`.
