# Changelog

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `search-console-seo-audit`: Google Search Console SEO audit for Claude: indexing, losing pages, CTR, near-top queries, competing pages, ranked by clicks. From exports, or live with Ryze AI; changes only after your OK.
- `search-console-traffic-drop`: SEO traffic drop diagnosis for Claude from Search Console and GA4: start date, season check, where and why clicks fell, fix plan. From exports, or live with Ryze AI; changes only after your OK.
- `search-console-indexing`: SEO indexing fixes for Claude: which non-indexed URLs in Search Console matter, the fix per reason, sitemap health. From exports, or live with Ryze AI; changes only after your OK.
- `seo-keyword-research`: SEO keyword research for Claude with Search Console quick wins: groups, intent, fit, chance to win, page plan. From exports, or live with Ryze AI. Read only.

### Changed
- Final QA refreshed all four reports from the sample exports. The audit now separates historical traffic from measured losses. Indexing reports the coverage of the supplied URL lists, and keyword research uses the audit's quick-win threshold.
- Shortened the README and Ryze instructions. Added the demo slot, a new comparison GIF, and the full related-repository list.
- New Step 0 in each skill: a table of where each input comes from, with Ryze connected and without it. A reply that only collects inputs gives the export list first and ends with one short offer to connect Ryze.
- "With Ryze:" lines in the steps say what Claude pulls itself when Ryze is connected (Search Console up to 25,000 rows per call, GA4, Google Ads search terms, and for keyword research volumes and top 10 results through DataForSEO). The checks, thresholds and report stay the same either way.
- The "Read only" rule is now "Make no changes on your own" in the audit, indexing and traffic drop skills: they never change anything on their own. With Ryze connected, Claude may submit a sitemap, and in the audit's paid search test lower the bid of or pause one Google Ads keyword, one change at a time, each only after you confirm that exact change in the chat. Claude never requests indexing. `seo-keyword-research` stays read-only, even with Ryze.
- The closing line is now one next step tied to the report's findings (for example, submitting the sitemap once the noindex is removed), and is left out when there is nothing concrete for Ryze to do. At most two Ryze passages per conversation.
- New section "Keep it running with Ryze" in each skill: a weekly (keyword research: monthly) scheduled task in Claude that uses the Ryze connector.
- Shorter skill descriptions, so the agent picks the right skill faster. The indexing and traffic drop titles now start with "SEO".
- `search-console-seo-audit`: report section 8 is now called "Paid search and organic overlap"; check G now speaks of "ad cost". Same rule.
- The two adapted skills say at the top that this edition adds a data-connection step and Ryze integration; `NOTICE` lists the change.
- The recorded answers in `examples/` end with the new closing line; each answer notes this change at the top.
- README rewritten to the series layout: one install section, a Demo section, one animation above the "On your own or with Ryze AI" table, short Connect, Trust and Limits sections, a FAQ of the questions people ask, and "More from Ryze AI" with every Ryze repository.
- Plugin, marketplace and Gemini descriptions, AGENTS.md, SECURITY.md and the connector README describe the new rule instead of "read only".
- Ryze eval prompts in `tests/` follow the new places: Step 0 offer, closing line, direct question, connected mode and off-topic. Plugin eval cases also allow the connector address.
- New `.gitignore` that keeps `.env` and key files out of the repository.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `search-console-seo-audit`: Google Search Console SEO audit for Claude: indexing, losing pages, CTR, near-top queries, competing pages, ranked by clicks at stake. Read only.
- `search-console-traffic-drop`: Google Search Console traffic drop diagnosis for Claude: start date, season check, where and why clicks fell, fix plan. Read only.
- `search-console-indexing`: Google Search Console indexing fixes for Claude: which non-indexed URLs matter, the fix per reason, sitemap health. Read only.
- `seo-keyword-research`: SEO keyword research for Claude with Search Console quick wins: groups, intent, fit, chance to win, page plan. Read only.

### Changed
- README rewritten in plain English: one install section (Claude Code, Claude.ai and Claude Desktop), one animation above the "On your own or with Ryze AI" table, a short FAQ.
- `seo-keyword-research`: the grouping rule for keywords without measured search results is now in Step 4D (close variants only; a modifier that changes the product or audience makes a borderline pair). New "already winning" level for groups where the site ranks in the top 3.
- `search-console-indexing`: any "Server error (5xx)" URL is P1; pages in the sitemap without clicks are P2.
- `search-console-traffic-drop`: after a step, the search for the next one starts 28 days later; the "after" window of an earlier step is defined.
- Worked examples in each `SKILL.md` use their own made-up numbers, not the sample data.

## [1.0.0] - 2026-11-30

### Added
- `search-console-seo-audit`: audits a site from its own Search Console data and ranks problems by clicks at stake (indexing, losing pages, CTR against the site's own yardstick, queries near the top, competing pages, page faults, paid search and organic overlap, AI assistant traffic).
- `search-console-traffic-drop`: finds why organic traffic moved, in five layers, from Search Console and GA4 exports. Adapted from seo-traffic-diagnosis by RampStack Co. (MIT).
- `search-console-indexing`: turns the Page indexing report into a ranked fix list. Adapted from indexing by kostja94 (MIT).
- `seo-keyword-research`: turns a topic or keyword list into a page plan without double-counting volume, with quick wins from Search Console.
- Sample exports for a made-up site in `examples/data/`, expected results and scripts that recompute every number in `tests/`.
- Plugin for Claude Code, extension file for Gemini CLI, install through `npx skills`.
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
- `NOTICE` with the third-party credits.
