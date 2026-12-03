# Example answer: `search-console-seo-audit` on the sample exports

Codex followed the skill on the included [sample exports](README.md) on 1 Dec 2026 and used Python for the calculations. Northtrail is fictional.

---

**Assumptions.** Brand terms: "northtrail" and "north trail". No value per click was given, so everything is in clicks. No main country was named, so all countries are included. Period: last 3 months (27 Aug to 26 Nov 2026) against the previous 3 months (27 May to 26 Aug 2026).

## 1. Verdict

Site clicks fell from 15,899 to 13,120 (−17.5%), while brand clicks grew 4.5%. The most urgent fix is the `noindex` tag on six blog guides. Those guides lost 986 clicks. Together with the trekking poles page (1,053 fewer clicks) and old tent guide (167 fewer clicks), they account for **2,206 fewer clicks**, about **735 a month** in this comparison.

The exported query rows cover 79% of site clicks. Missing rows can include queries Google hides for privacy.

## 2. Indexing

| Reason | Pages | Example URLs | Status | Fix |
|---|---|---|---|---|
| Excluded by 'noindex' tag | 9 | `/blog/day-hike-packing-list`, `/blog/hiking-boot-sizing-guide` and 4 more guides | **critical** for the 6 guides (2,699 clicks last period, all in the sitemap); normal for `/cart`, `/account/login`, `/search` | remove `noindex` from the guide template, then inspect the 6 URLs and request indexing |
| Not found (404) | 14 | `/blog/old-tent-guide` | **critical** for this one (175 clicks last period, in the sitemap); 13 old product URLs had no clicks | 301 `/blog/old-tent-guide` to the closest live guide; take it out of the sitemap |
| Server error (5xx) | 2 | `/pages/store-locator`, `/collections/sale?page=2` | **critical** | fix the server error |
| Soft 404 | 5 | `/collections/snowshoes` and 4 more empty collections, all in the sitemap | fix | add products, or return 404 and remove them from the sitemap |
| Crawled - currently not indexed | 212 | 168 filter URLs (`?color=&size=`), 18 `/blog/tag/` pages, 20 `/_next/static/` files, 6 old product pages | mostly normal; 24 of these are in the sitemap | keep filter URLs and static files out of the sitemap; decide on the tag and old product pages |
| Discovered - currently not indexed | 340 | `?sort_by=…&page=…` URLs | low-value URL pattern | stop linking sort URLs; keep them out of the sitemap |
| Duplicate, Google chose different canonical than user | 3 | `/collections/hiking-boots/women` and 2 more | check | point canonicals and links to `/collections/womens-hiking-boots` |
| Page with redirect, Alternate page with proper canonical tag, Blocked by robots.txt | 25, 48, 31 | URL lists unavailable | counts only | verify intended exclusions |

For a fix plan per URL, use `search-console-indexing`.

## 3. Losing pages

Rule: clicks down 30% or more and by at least 159 clicks (1% of the previous period's 15,899 site clicks is larger than 20).

| Page | Clicks before | Clicks now | Change | Likely cause | Fix |
|---|---|---|---|---|---|
| `/products/trekking-poles-carbon` | 1,394 | 341 | −76% | rankings lost: position 2.5 to 5.7, impressions −5%. The crawl shows its canonical points to `?variant=1` | set a self-referencing canonical; check the Google-selected canonical in URL Inspection |
| `/blog/how-to-layer-for-hiking` | 1,012 | 462 | −54% | CTR fell: position 2.1 to 2.2, impressions +4%. The result page or snippet may have changed | look at the live result page; then test a title that promises what an overview cannot (a printable layering chart) |
| `/collections/hiking-sandals` | 669 | 155 | −77% | demand fell: impressions −76%, position 3.3 to 3.4. Summer product | none now; compare with the same months last year |
| `/blog/day-hike-packing-list` | 850 | 526 | −38% | noindex (see Indexing) | remove `noindex` |
| `/blog/hiking-boot-sizing-guide` | 512 | 318 | −38% | noindex (see Indexing) | remove `noindex` |
| `/blog/old-tent-guide` | 175 | 8 | −95% | 404 in the crawl (see Indexing) | 301 to a live guide |

`Dates.csv` shows two steps across the site: early September and mid-October. For a dated diagnosis, use `search-console-traffic-drop`.

## 4. Title and snippet fixes (check C)

Yardstick: median CTR of non-brand queries with at least 100 impressions, by position: 1 to under 2: 19.44% (5 queries); 2 to under 3: 12.59% (12); 3 to under 4: 8.86% (4); 4 to under 6: 5.23% (6); 6 to 10: 2.70% (6).

| Page | Query | Position | CTR | Group median | Clicks missed per month (scenario) | Label |
|---|---|---|---|---|---|---|
| `/blog/how-to-clean-hiking-boots` | how to clean hiking boots | 1.6 | 5.56% | 19.44% | 125 | result page not checked; how-to queries often show an AI Overview |
| `/blog/how-to-layer-for-hiking` | how to layer for hiking | 2.1 | 5.77% | 12.59% | 118 | result page not checked; also a losing page above, do not add the two |
| `/blog/best-hiking-boots` | best hiking boots | 2.6 | 3.00% | 12.59% | 96 | result page not checked; two pages compete (check E) |
| `/blog/how-to-layer-for-hiking` | layering system hiking | 2.4 | 5.38% | 12.59% | 31 | result page not checked |
| `/products/insulated-bottle-750` | insulated water bottle | 4.8 | 0.80% | 5.23% | 22 | result page not checked; product queries often show shopping ads |

Suggested titles:
- `/blog/how-to-clean-hiking-boots`: now "Boot Care | Northtrail". Try "How to Clean Hiking Boots (Leather and Synthetic) in 5 Steps | Northtrail".
- `/blog/best-hiking-boots`: add an H1 and check how the article and collection differ in search intent (E).

## 5. Near the top (check D)

Yardstick for positions 1 to under 3: one median over 17 non-brand queries, 12.73%.

| Query | Page | Position | Impressions | Clicks gained per month (scenario) | Action |
|---|---|---|---|---|---|
| ultralight tent 2 person | `/collections/ultralight-tents` | 7.2 | 2,400 | 82 | add a short buying guide section; link from the tents guides |
| hiking gps watch | `/blog/best-hiking-gps-watch` | 13.5 | 1,900 | 79 | page two: refresh the article; a long shot |
| hiking pants women | `/collections/womens-hiking-pants` | 8.4 | 1,800 | 61 | answer fit and fabric questions on the page |
| hiking boots | `/collections/hiking-boots` | 6.3 | 2,100 | 61 | put "Hiking Boots" in the title (now "Shop Boots"); link from the boots guides |
| hiking backpack 30l | `/collections/hiking-backpacks` | 4.4 | 1,900 | 49 | add a 30-litre filter landing section |
| camping hammock | `/collections/hammocks` | 11.8 | 900 | 37 | page two; add internal links |
| headlamp rechargeable | `/products/headlamp-r400` | 6.8 | 1,100 | 37 | mention "rechargeable" in title and first lines |
| bear canister | `/products/bear-canister` | 15.2 | 600 | 25 | page two; low priority |
| camping pillow | `/products/camping-pillow` | 5.1 | 700 | 16 | small; internal links |
| summer hiking hat | `/products/summer-hiking-hat` | 4.0 | 700 | 16 | seasonal; revisit in spring |

One more row (hiking gaiters, 16 a month) is left out. Also near the top but counted in other checks: trekking poles and carbon trekking poles (losing page), tent setup guide (404), insulated water bottle (check C).

## 6. Competing pages (check E)

| Query | Pages and their share of impressions / clicks | Owner | Action |
|---|---|---|---|
| best hiking boots | `/blog/best-hiking-boots` 56.7% / 55.6%; `/collections/hiking-boots` 43.3% / 44.4% | `/blog/best-hiking-boots` (a "best" query wants a comparison) | re-target the collection page at "hiking boots", where it ranks 6.3; link from the article to the collection. Check each page's intent before merging |

## 7. Page faults (check F, from the crawl)

| URL | Fault | Fix |
|---|---|---|
| `/blog/day-hike-packing-list`, `/blog/hiking-boot-sizing-guide` | `noindex, follow` | remove `noindex` |
| `/products/trekking-poles-carbon` | canonical points to `?variant=1` | self-referencing canonical |
| `/blog/old-tent-guide` | 404 | 301 to a live guide |
| `/blog/best-hiking-boots` | no H1 | add an H1 matching the title |
| `/collections/hiking-boots` | title misses its top query "hiking boots" | "Hiking Boots for Men and Women \| Northtrail" |
| `/blog/how-to-clean-hiking-boots` | title misses its top query | see check C |
| `/collections/rain-jackets` | title misses "hiking" (top query "hiking rain jacket") | "Hiking Rain Jackets \| Northtrail" |
| `/collections/hiking-backpacks` | title misses "lightweight"; same meta description as the home page | write its own description; consider "Lightweight Hiking Backpacks" |
| `/products/insulated-bottle-750` | 2 internal links (rule of thumb: at least 3) | link from accessories and hiking guides |

## 8. Paid search and organic overlap (check G) and AI assistants (check H)

| Term | Ad cost (3 months) | Organic position | Action |
|---|---|---|---|
| merino hiking socks | 860.40 | 1.3 | candidate for a 2-to-4-week test with a conversion stop rule |
| lightweight hiking backpack | 540.20 | 1.7 | same test on a separate keyword |
| northtrail (brand) | 310.00 | brand | do not cut automatically; test only with a stop rule |
| kids hiking boots | 420.00, 12 conversions | not found in this export | filter Search Console for this exact query before calling it a content gap |

The two non-brand terms cost 1,400.60 in 3 months (about 467 a month). That is an upper bound for both terms combined. Before testing one term, check which keyword triggered it and agree on a conversion stop rule.

AI assistants sent 572 of 35,046 sessions (1.6%): chatgpt.com 410, perplexity.ai 96, gemini.google.com 38, claude.ai 17, copilot.microsoft.com 11.

## 9. Top 5 actions

1. **Developer:** remove `noindex` from the blog guide template; inspect the 6 guides and request indexing. The guides lost about 329 clicks a month in this comparison.
2. **Developer:** fix the canonical on `/products/trekking-poles-carbon`. The page lost about 351 clicks a month in this comparison.
3. **Developer:** fix the 2 server errors; 301 `/blog/old-tent-guide`; clean the sitemap (soft 404s, tag pages, old products).
4. **Content:** new title for `/blog/how-to-clean-hiking-boots` and a check of the result page for the layering guide (scenario: up to about 240 clicks a month together).
5. **Content:** give "best hiking boots" to the article and "hiking boots" to the collection page; fix the collection title.

Checks A to H ran on the exports. The files contained no live search results, mobile rendering, or Core Web Vitals data. The click estimates in checks C and D are scenarios.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-seo-skills&utm_content=example_next_search_console_seo_audit), I can submit your sitemap once the `noindex` is off the six blog guides and you confirm, then inspect those six URLs next Monday.
