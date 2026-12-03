# Example answer: `search-console-traffic-drop` on the sample exports

Codex followed the skill on the included [sample exports](README.md) on 1 Dec 2026 and used Python for the calculations. Northtrail is fictional.

---

**Assumptions.** Brand terms: "northtrail" and "north trail". Site changes, from your message: a theme update on 1 September and a new blog template on 14 October. The compare export covers the last 3 months against the previous 3 months, so section and page numbers dilute the October drop; the daily numbers do not.

## 1. Summary

Daily clicks show **two drops**.

- **10 September, −11.6%.** The trekking poles page may have contributed. It fell from position 2.5 to 5.7 in the three-month comparison, and its canonical points to a variant. Use page data for the September windows and check which canonical Google chose.
- **17 October, −18.6%.** Six blog guides appear in the noindex list, and the crawl confirms the tag on two. The 14 October template change is the leading explanation. Check the template and its change history before removing the tag.

The September window rose 0.4% last year and the October window fell 0.3%. Both seasonal moves were small.

## 2. Layer by layer

**Layer 1: the change is real.**
- Start dates from daily clicks (7-day average at least 10% below the 28 days before, for two weeks running): **10 Sep 2026** (171 to 153 clicks a day) and **17 Oct 2026** (151 to 135, then 122).
- October step: Search Console clicks 4,235 to 3,449 (−18.6%); GA4 organic sessions 4,530 to 3,696 (−18.4%). The changes are within 1 percentage point, so these numbers give little evidence of a tracking break.
- Season: the same windows a year earlier, 4,463 to 4,451 (−0.3%). Unexplained: −18.3 points.
- September step: 4,793 to 4,238 (−11.6%); GA4 sessions fell from 5,122 to 4,529 (−11.6%). Last year clicks rose 0.4%. Unexplained change: −12.0 points.

**Layer 2: where.** Last 3 months against the previous 3 months: site −17.5% (15,899 to 13,120).

| Segment | Clicks before | Clicks after | Change | Share of clicks lost | Share of clicks before | Carries the drop? |
|---|---|---|---|---|---|---|
| `/blog/` | 4,187 | 2,459 | −41.3% | 62.2% | 26.3% | **yes** (2.4 times its share) |
| `/products/` | 3,128 | 2,078 | −33.6% | 37.8% | 19.7% | **yes** (1.9 times) |
| `/collections/` | 4,127 | 3,943 | −4.5% | 6.6% | 26.0% | no |
| home page `/` | 4,281 | 4,450 | +3.9% | gained | 26.9% | no |

- Brand queries +4.5%, non-brand −27.5%: The query rows point toward non-brand losses.
- Every country moves with the site (−16.1% to −19.7%, all within 5 points of −17.5%). Every device too (mobile −17.6%, desktop −17.3%, tablet −17.6%). This comparison shows no clear country or device concentration.

**Layer 3: which pages.** Losers: clicks down 30% or more and by at least 159 (1% of previous site clicks).

| Page | Clicks before | After | Change | Impressions | Position | Reading | Action |
|---|---|---|---|---|---|---|---|
| `/products/trekking-poles-carbon` | 1,394 | 341 | −76% | −5% | 2.5 to 5.7 | rankings lost | refresh after the canonical fix (Layer 4) |
| `/blog/how-to-layer-for-hiking` | 1,012 | 462 | −54% | +4% | 2.1 to 2.2 | CTR fell | check the live result page (AI Overview?); refresh the title |
| `/collections/hiking-sandals` | 669 | 155 | −77% | −76% | 3.3 to 3.4 | demand fell (summer product) | none |
| `/blog/day-hike-packing-list` | 850 | 526 | −38% | −38% | 2.4 to 2.4 | **needs_validation** (in the noindex list) | fix indexing first; no rewrite |
| `/blog/hiking-boot-sizing-guide` | 512 | 318 | −38% | −38% | 1.9 to 1.9 | **needs_validation** (in the noindex list) | fix indexing first; no rewrite |
| `/blog/old-tent-guide` | 175 | 8 | −95% | −80% | 3.1 to 6.5 | **needs_validation** (in the 404 list) | 301 to the closest live guide |

The other four noindexed guides each lost fewer than 159 clicks in the three-month comparison. Together the six guides went from 2,699 to 1,713 clicks.

**Layer 4: what broke.**
- All six blog guides are in "Excluded by 'noindex' tag". The two in the crawl (`/blog/day-hike-packing-list`, `/blog/hiking-boot-sizing-guide`) show `noindex, follow`. Check whether the 14 October template change introduced the tag.
- `/products/trekking-poles-carbon` has a canonical to `/products/trekking-poles-carbon?variant=1` in the crawl. A canonical to another URL can make Google rank a different URL or rank this one lower. Check the theme change history and the canonical Google chose in URL Inspection.
- `/blog/old-tent-guide` returns 404.

**Layer 5: outside.** The October indexing evidence is strong. The September cause remains open. Check ranking updates, manual actions, and the affected search results to test the September explanation.

## 3. Fixes

1. **Developer, now:** remove `noindex` from the blog guide template. Check the page source and the `X-Robots-Tag` header of all six guides.
2. **Developer, now:** set a self-referencing canonical on `/products/trekking-poles-carbon` (and check other product pages from the same theme).
3. **Developer:** 301 `/blog/old-tent-guide` to the closest live guide; remove it from the sitemap.
4. **You, in Search Console:** inspect the six guides and the trekking poles page (7 URLs, under the limit of 10), request indexing, and click "Validate fix" on the noindex reason.
5. **Content:** look at the live result page for "how to layer for hiking". If an AI Overview now answers it, test a title and intro that offer more than the overview (a printable layering chart, temperatures per layer).

## 4. What to watch

Each week, for the six guides and the trekking poles page: clicks, impressions and position. Recovery looks like clicks back near the "before" level (about 151 clicks a day site-wide) once Google recrawls. Timing is not guaranteed; watch the noindex count in Page indexing fall to 3 (cart, login, search).

## 5. Not checked

Live result pages, ranking update dates, server logs and the deploy log itself (only your dates), rank history from a tool.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-seo-skills&utm_content=example_next_search_console_traffic_drop), I can re-pull the six blog guides and the trekking poles page every Monday and tell you when their clicks are back near the before level, and submit the sitemap once the template fix is live and you confirm.
