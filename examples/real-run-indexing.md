# Example answer: `search-console-indexing` on the sample exports

Codex followed the skill on the included [sample exports](README.md) on 1 Dec 2026 and used Python for the calculations. Northtrail is fictional.

---

## 1. Verdict

Search Console lists 689 URLs as not indexed. The supplied lists cover 585 URLs. **Nine are P1**: six blog guides with a `noindex` tag, one deleted guide that returns 404, and two URLs with server errors. The P1 pages brought **2,874 clicks** in the previous 3 months. Most reviewed URLs are filters, sort pages, or static files. Remove `noindex` from the blog guide template first.

The sitemap needs work too: 37 of its 72 URLs (51.4%) appear in the supplied lists.

## 2. P1: fix now

| URL | Reason | Clicks before / last 3 months | In sitemap | Fix |
|---|---|---|---|---|
| `/blog/day-hike-packing-list` | noindex | 850 / 526 | yes | remove `noindex` |
| `/blog/hiking-boot-sizing-guide` | noindex | 512 / 318 | yes | remove `noindex` |
| `/blog/how-to-waterproof-a-jacket` | noindex | 412 / 256 | yes | remove `noindex` |
| `/blog/tent-camping-checklist` | noindex | 375 / 232 | yes | remove `noindex` |
| `/blog/how-to-choose-a-sleeping-bag` | noindex | 288 / 219 | yes | remove `noindex` |
| `/blog/blister-prevention` | noindex | 262 / 162 | yes | remove `noindex` |
| `/blog/old-tent-guide` | Not found (404) | 175 / 8 | yes | 301 to the closest live guide (for example `/blog/tent-camping-checklist`), take it out of the sitemap, fix internal links |
| `/pages/store-locator` | Server error (5xx) | not in export | yes | fix the server error (always P1) |
| `/collections/sale?page=2` | Server error (5xx) | not in export | no | fix the server error (always P1) |

Check whether the six guides share a template setting. After the fix, check the page source and the `X-Robots-Tag` header.

## 3. P2: decide

| Pattern | URLs | Reason | Choice to make |
|---|---|---|---|
| `/blog/tag/…` pages | 18 | Crawled - currently not indexed | tag pages with a few links are thin: add a real intro and keep them, or set `noindex, follow` and take them out of the sitemap |
| old product pages (`/products/…-old`, `…-discontinued`, `…-2019`) | 6 | Crawled - currently not indexed | 301 to the current product if one exists, otherwise 410; take them out of the sitemap |
| empty collections (`/collections/snowshoes` and 4 more) | 5 | Soft 404 | add products, or return a real 404 and take them out of the sitemap |

## 4. P3: usually fine

| Pattern | URLs | Reason | Why no action |
|---|---|---|---|
| filter URLs `?color=…&size=…` | 168 | Crawled - currently not indexed | parameter pages; keep a canonical to the main collection and keep them out of the sitemap |
| `/_next/static/…?dpl=…` | 20 | Crawled - currently not indexed | static files; normal. Do not block `/_next/` in robots.txt; use `X-Robots-Tag: noindex` only if you need to keep those assets out of search |
| sort URLs `?sort_by=…&page=…` | 340 | Discovered - currently not indexed | low-value parameter URLs; stop linking them from crawlable links |
| old product URLs | 13 | Not found (404) | no clicks reported and outside the sitemap; 404 is right. Remove any internal links to them |
| `/collections/hiking-boots/women` and 2 more | 3 | Duplicate, Google chose different canonical than user | point their canonical and links to `/collections/womens-hiking-boots` |
| `/cart`, `/account/login`, `/search` | 3 | noindex | intentional |

## 5. Reason summary

| Reason | Pages | P1 | P2 | P3 | Normal? |
|---|---|---|---|---|---|
| Excluded by 'noindex' tag | 9 | 6 | 0 | 3 | no: 6 guides blocked |
| Crawled - currently not indexed | 212 | 0 | 24 | 188 | mostly |
| Discovered - currently not indexed | 340 | 0 | 0 | 340 | yes |
| Not found (404) | 14 | 1 | 0 | 13 | mostly |
| Soft 404 | 5 | 0 | 5 | 0 | no |
| Server error (5xx) | 2 | 2 | 0 | 0 | no |
| Duplicate, Google chose different canonical than user | 3 | 0 | 0 | 3 | check |
| Page with redirect | 25 | - | - | - | unknown without URLs |
| Alternate page with proper canonical tag | 48 | - | - | - | yes (no URL list given) |
| Blocked by robots.txt | 31 | - | - | - | unknown without URLs |

## 6. Sitemap health and URL Inspection

- Sitemap: 72 URLs, 37 in the supplied issue lists (51.4%). After the P1 and P2 fixes it should list only canonical, indexable pages that answer 200. Then resubmit it in Search Console (Indexing > Sitemaps).
- URL Inspection, 9 URLs (under the limit of 10): the six guides, `/blog/old-tent-guide` (check the redirect), `/pages/store-locator` and `/collections/sale?page=2`. For each fixed guide, check "URL is on Google" and click **Request indexing**. Then click **Validate fix** on each reason.

## 7. Not checked

The URL lists for "Page with redirect", "Alternate page with proper canonical tag" and "Blocked by robots.txt" were unavailable. Those reasons account for 104 URLs. The export does not show whether those exclusions were intended. Live headers and rendering were outside this check.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-seo-skills&utm_content=example_next_search_console_indexing), I can submit your sitemap once the six guides lose their `noindex` and the 404 is redirected, after you confirm, then inspect the 9 P1 pages next Monday.
