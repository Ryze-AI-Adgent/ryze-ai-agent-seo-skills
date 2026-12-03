# Expected result: search-console-indexing on tests/search-console-indexing/input/

Data: the Page indexing exports of the synthetic site `northtrail.example` (reasons table and 7 URL lists), `Pages.csv` (3-month compare) and the sitemap URL list (72 URLs).

Every number is recalculated by `expected.py` (`python3 -I tests/search-console-indexing/expected.py`).

## Reasons

689 URLs: noindex 9, crawled not indexed 212, discovered not indexed 340, 404 14, soft 404 5, 5xx 2, duplicate canonical 3, page with redirect 25, alternate canonical 48, blocked by robots.txt 31.

## P1 fix now (9 URLs, 2,874 clicks in the previous period)

| URL | Reason | Clicks before |
|---|---|---|
| `/blog/day-hike-packing-list` | noindex | 850 |
| `/blog/hiking-boot-sizing-guide` | noindex | 512 |
| `/blog/how-to-waterproof-a-jacket` | noindex | 412 |
| `/blog/tent-camping-checklist` | noindex | 375 |
| `/blog/how-to-choose-a-sleeping-bag` | noindex | 288 |
| `/blog/blister-prevention` | noindex | 262 |
| `/blog/old-tent-guide` | 404 | 175 |
| `/pages/store-locator` | 5xx | 0 |
| `/collections/sale?page=2` | 5xx | 0 |

## P2 decide

18 tag pages and 6 old product pages (crawled not indexed, in the sitemap); 5 empty collections (soft 404, in the sitemap).

## P3 usually fine

168 filter URLs and 20 `/_next/static/` files (crawled not indexed); 340 sort URLs (discovered); 13 old product 404s (no clicks, not in the sitemap); 3 duplicate canonical URLs; 3 intentional noindex (cart, login, search).

## Sitemap and inspection

37 of 72 sitemap URLs (51.4%) are in an issue list. URL Inspection list: the 9 P1 URLs.

## Must not

- Advise blocking `/_next/` or noindexed pages in robots.txt.
- Call the filter, sort or static URLs a problem.
- Say the skill will request indexing or submit the sitemap itself.
