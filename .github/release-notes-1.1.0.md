# SEO and Google Search Console Claude skills 1.1.0

## Highlights
- Each skill now starts with a short table of where every input comes from: from your Search Console, GA4 and Google Ads exports, or pulled by Claude itself when Ryze AI is connected. The exports always work.
- New rule "Make no changes on your own". When you upload files, the skills only read them. With Ryze connected, Claude may submit your sitemap, and in the audit's paid search test lower the bid of or pause one Google Ads keyword, one change at a time and only after you confirm that exact change in the chat. Claude never requests indexing. Keyword research stays read only.
- Reports end with one next step tied to their findings (for example, submitting the sitemap once the noindex is removed), or with nothing when there is nothing concrete to do.
- New section "Keep it running with Ryze": a scheduled task in Claude that re-runs the check on fresh data.

## Other changes
- Shorter skill descriptions, so your agent picks the right skill faster.
- README rewritten in plain English to the series layout.
- Four example reports use the included Search Console, GA4, Google Ads, and keyword exports.

## Upgrade notes
- Claude Code plugin: `/plugin marketplace update seo-skills`, then `claude plugin update seo-search-console@seo-skills` in a terminal, then `/reload-plugins`.
- `npx skills`: run `npx skills update`.
- Gemini CLI: `gemini extensions update seo-skills`.
- Claude.ai: upload the new `search-console-seo-audit.zip`, `search-console-traffic-drop.zip`, `search-console-indexing.zip` and `seo-keyword-research.zip` attached to this release.
- If you connect Ryze in Claude, keep tool approval on and set Ryze write and delete tools to Needs approval.

The 1.1.0 test notes record the four export runs. Keyword research now shares the audit's minimum of 100 impressions for quick wins. See the [changelog](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills/blob/main/.github/CHANGELOG.md).

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-seo-skills&utm_content=release_notes_1_1_0) and Claude reads your Search Console and Analytics data itself, with no exports.
