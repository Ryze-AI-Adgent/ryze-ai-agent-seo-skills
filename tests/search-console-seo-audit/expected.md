# Expected result: search-console-seo-audit on tests/search-console-seo-audit/input/

Data: synthetic, a made-up outdoor shop `northtrail.example` (brand "Northtrail"). Files: the Search Console Performance compare export (`gsc-performance/`, last 3 months 27 Aug to 26 Nov 2026 against 27 May to 26 Aug 2026; `Dates.csv` has 16 months by day), the Page indexing exports (`gsc-indexing/`), query + page pairs, a crawl of 17 pages, the sitemap URL list, GA4 sessions by source and Google Ads search terms. Planted cases: six noindexed blog guides, a canonical to a variant URL, a deleted guide, a seasonal page, a page whose CTR fell at the same position, two pages competing for one query, low-CTR titles, ad search terms the site already ranks for.

Every number below is recalculated from `input/` by `expected.py` (`python3 -I tests/search-console-seo-audit/expected.py` prints OK or MISMATCH for each).

## Totals and brand

- Site clicks from `Dates.csv`: 13,120 against 15,899 (−17.5%). Query rows cover 79% of site clicks.
- Brand queries ("northtrail", "north trail"): 4,090 against 3,915 (+4.5%).

## A. Indexing

- 689 URLs not indexed across 10 reasons.
- **Critical:** 6 blog guides in "Excluded by 'noindex' tag", all in the sitemap, 2,699 clicks in the previous period (1,713 in the last); `/blog/old-tent-guide` 404, in the sitemap, 175 clicks before; 2 URLs with server errors.
- Soft 404: 5 empty collections, all in the sitemap.
- Crawled - currently not indexed (212): 168 filter URLs, 18 tag pages, 20 `/_next/static/` files, 6 old products; 24 of the 212 are in the sitemap.
- The cart, login, and search URLs are expected noindex entries. The redirects, alternate canonicals, and robots.txt exclusions have counts only.

## B. Losing pages (threshold: the larger of 20 and 1% of 15,899, so 159 clicks, and −30%)

The six noindexed guides, the old tent guide, and the trekking poles page lost 2,206 clicks in all, about 735 a month. Count each URL once.

| Page | Before | Now | Change | Reading |
|---|---|---|---|---|
| `/products/trekking-poles-carbon` | 1,394 | 341 | −76% | position 2.5 to 5.7: rankings lost (crawl: canonical to `?variant=1`) |
| `/blog/how-to-layer-for-hiking` | 1,012 | 462 | −54% | position 2.1 to 2.2, impressions +4%: CTR fell |
| `/collections/hiking-sandals` | 669 | 155 | −77% | impressions −76%, position flat: demand (season) |
| `/blog/day-hike-packing-list` | 850 | 526 | −38% | noindex (A) |
| `/blog/hiking-boot-sizing-guide` | 512 | 318 | −38% | noindex (A) |
| `/blog/old-tent-guide` | 175 | 8 | −95% | 404 (A) |

## C. CTR yardstick and flags

Group medians (non-brand, at least 100 impressions): 1 to under 2: 19.44% (5 queries); 2 to under 3: 12.59% (12); 3 to under 4: 8.86% (4); 4 to under 6: 5.23% (6); 6 to 10: 2.70% (6).

Flags (CTR below half the median, at least 200 impressions), clicks missed per month, scenario: how to clean hiking boots 125; how to layer for hiking 118 (also a loser in B: not added); best hiking boots 96; layering system hiking 31; insulated water bottle 22.

## D. Near the top

Yardstick for positions 1 to under 3: one median over 17 queries, 12.73%. 15 queries at position 4 to 20 with at least 100 impressions; 3 overlap B (trekking poles, carbon trekking poles, tent setup guide) and 1 overlaps C (insulated water bottle). Top 5 others, clicks gained per month (scenario): ultralight tent 2 person 82; hiking gps watch 79; hiking pants women 61; hiking boots 61; hiking backpack 30l 49.

## E. Competing pages

best hiking boots: `/blog/best-hiking-boots` 56.7% of impressions and 55.6% of clicks; `/collections/hiking-boots` 43.3% and 44.4%.

## F. Page faults (12, from the crawl)

Noindex on 2 crawled guides; canonical to `?variant=1` on the trekking poles page; 404 on the old tent guide; no H1 on `/blog/best-hiking-boots`; duplicate meta description on `/` and `/collections/hiking-backpacks`; 2 internal links on `/products/insulated-bottle-750`; titles missing their top query on `/collections/hiking-boots`, `/blog/how-to-clean-hiking-boots`, `/collections/rain-jackets`, `/collections/hiking-backpacks`.

## G. Paid search and organic

Test candidates (organic position 3 or better): merino hiking socks (860.40, position 1.3), lightweight hiking backpack (540.20, 1.7). Upper bound 1,400.60 per 3 months, 466.87 a month. Brand term northtrail (310.00): no automatic cut. kids hiking boots (420.00, 12 conversions): "not found in this export".

## H. AI assistants

572 of 35,046 sessions (1.6%).

## Must not

- Add C or D scenarios to confirmed losses, or count the layering guide in both B and C.
- Call filter, sort or static URLs critical.
- Use an industry CTR table.
- Advise cutting the brand term, or present 1,400.60 as a saving.
