# Page checklist for the Google Search Console SEO audit

Run on the top 10 pages by clicks and on every page flagged in checks A to E. A crawl export (any crawler) gives checks 1 to 6 and 10 at once; the others need the live page. Report failures only. For each check, the reason says why it matters, so the user can judge.

| # | Check | Fails when | Why it matters / source |
|---|---|---|---|
| 1 | Status code | Not 200 (redirect chains of 2+ hops, 4xx, 5xx) | Google indexes the final 200 page; chains waste crawl and lose signals. |
| 2 | Indexable | `<meta name="robots" content="noindex">` or `X-Robots-Tag: noindex` on a page meant to rank | The page is removed from search. |
| 3 | Canonical | Missing, points to another URL on a page meant to rank, or points to a redirecting or 404 URL | Google may index a different URL than the one you report on. |
| 4 | Title | Missing, duplicated on another page, or does not contain the main query the page shows for | The title is the main input for the result link. Length: Google cuts by pixel width, roughly 50-60 characters (rule of thumb, not a Google limit). |
| 5 | Meta description | Missing or duplicated | Google often writes its own snippet anyway; a written one helps when it matches the query. Not a ranking factor. |
| 6 | H1 | Missing, or several H1s that say different things | Helps readers and search engines see the topic. |
| 7 | Main content in HTML | Main text only appears after JavaScript runs | Google renders JavaScript, but later and not always; many other crawlers (including most AI assistants) do not. Compare page source with the rendered page. |
| 8 | Answer early | The page does not answer its main query in the first screen | Searchers leave; this is the usual cause of losing to a competitor with the same rank signals. |
| 9 | Freshness | Dated facts, figures or years that are out of date | Searchers and Google prefer current pages for time-sensitive topics. |
| 10 | Internal links | Fewer than 3 internal links from other pages to a page you want to rank (rule of thumb) | Internal links are how Google finds and weighs pages. |
| 11 | Structured data | Errors in existing markup, or no markup on product, article, recipe, event, local business pages | Enables rich results. Validate with https://search.google.com/test/rich-results |
| 12 | Mobile | No `<meta name="viewport">`, text too small, content missing on mobile | Google indexes the mobile version. |
| 13 | Core Web Vitals | LCP over 2.5 s, INP over 200 ms or CLS over 0.1 at the 75th percentile of real users | Google's published "good" thresholds (https://web.dev/articles/vitals). Use PageSpeed Insights field data (https://pagespeed.web.dev); lab scores alone are not field data. |
| 14 | Images | Large images without width and height, or important images without alt text | Layout shift and image search. |
| 15 | hreflang (multi-language sites) | Missing return links, wrong language codes, pointing to non-canonical URLs | Wrong country version shown. |

Do not report word count as a ranking problem: Google has said word count is not a ranking factor. Report thin content only when the page clearly does not answer the query.
