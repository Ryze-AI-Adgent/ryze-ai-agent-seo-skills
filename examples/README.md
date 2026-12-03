# Examples and sample data

Everything here is made up: `northtrail.example` is a fictional online shop for hiking gear. The files have the same columns as the real exports, so you can try the skills without your own data.

## Example answers

| Skill | Answer on the sample data |
|---|---|
| `search-console-seo-audit` | [real-run-audit.md](real-run-audit.md) |
| `search-console-traffic-drop` | [real-run-traffic-drop.md](real-run-traffic-drop.md) |
| `search-console-indexing` | [real-run-indexing.md](real-run-indexing.md) |
| `seo-keyword-research` | [real-run-keywords.md](real-run-keywords.md) |

Codex followed each skill on these files on 1 Dec 2026 and used Python for the calculations. The [test notes](../tests/README.md) describe what was checked.

## Sample data (`data/`)

| File | Like the real export from | Used by |
|---|---|---|
| `gsc-performance/Queries.csv`, `Pages.csv`, `Countries.csv`, `Devices.csv` | Search Console, Performance, "Compare last 3 months to previous period" | audit, traffic drop, indexing, keyword research |
| `gsc-performance/Dates.csv` | Search Console, Performance, last 16 months by day | audit, traffic drop |
| `gsc-query-page-pairs.csv` | Looker Studio or the Search Console API (Query and Landing page) | audit, keyword research |
| `gsc-indexing/Critical issues.csv` and one file per reason | Search Console, Indexing > Pages, "Why pages aren't indexed" | audit, traffic drop, indexing |
| `sitemap-urls.csv` | the site's sitemap | audit, indexing |
| `crawl-pages.csv` | a crawler export of 17 pages | audit, traffic drop |
| `ga4-organic-sessions-daily.csv` | GA4 Explore, organic sessions by day | traffic drop |
| `ga4-session-source.csv` | GA4 Traffic acquisition by session source | audit |
| `google-ads-search-terms.csv` | Google Ads search terms, same dates | audit |
| `keyword-planner.csv` | Google Keyword Planner (simplified: the real file is UTF-16 with two title lines) | keyword research |

## Try it

Install the skills, start a new chat, attach the files a skill needs and ask, for example, "Audit my site's SEO from these Search Console exports. The site is northtrail.example and the brand is Northtrail." Compare your answer with the example above.
