# Example answer: `seo-keyword-research` on the sample exports

Codex followed the skill on the included [sample exports](README.md) on 1 Dec 2026 and used Python for the calculations. Northtrail is fictional.

---

**Sources.** Keyword Planner: average monthly searches, last 12 months, bids in EUR. Search Console: `Queries.csv` and query + page pairs, 27 Aug to 26 Nov 2026 (monthly impressions = 3-month impressions / 3). No search results were measured, so every group is **grouped by wording**.

## 1. Summary

I reviewed 30 keywords and kept 26 in 22 groups. Four close-variant pairs were merged without adding their volume: adding them would have counted 366,480 searches a month instead of the reference 244,680. Four keywords were excluded. Start with these three groups:
1. **hiking boots** (74,000): you already rank 6.3 with `/collections/hiking-boots`; improve that page.
2. **trekking poles** (33,100): you rank 5.6, but with one product page (`/products/trekking-poles-carbon`). A generic query like this usually wants a category page; consider a trekking poles collection.
3. **carbon trekking poles** (2,900): the product page ranks 5.9. Improve that page for this specific query. Check the search results before giving the broader term a category page.

Order rule: business fit first, then chance to win (high, medium, unknown, low), then volume. Reorder it if your margins say otherwise.

## 2. Pages to create or improve

| # | Group (head term) | Intent | Action | Page | Evidence | Volume | Ad-cost index* | Fit | Chance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | hiking boots (+ hiking boot) | transactional | improve | `/collections/hiking-boots` | query + page pair, position 6.3 | 74,000 | 118,400 | 3 | high |
| 2 | trekking poles (+ trekking pole) | transactional | improve for now | `/products/trekking-poles-carbon` | pair, position 5.6 | 33,100 | 39,720 | 3 | high |
| 3 | carbon trekking poles | transactional | improve | `/products/trekking-poles-carbon` | pair, position 5.9 | 2,900 | 3,770 | 3 | high |
| 4 | hiking socks | transactional | create | new page | none | 27,100 | 32,520 | 3 | unknown |
| 5 | waterproof hiking boots | transactional | create | new page | none | 18,100 | 30,770 | 3 | unknown |
| 6 | kids hiking boots | transactional | create | new page | none | 9,900 | 13,860 | 3 | unknown |
| 7 | hiking socks women | transactional | create | new page | none | 4,400 | 5,280 | 3 | unknown |
| 8 | wide hiking boots | transactional | create | new page | none | 2,400 | 3,600 | 3 | unknown |
| 9 | collapsible trekking poles | transactional | create | new page | none | 1,600 | 1,760 | 3 | unknown |
| 10 | trekking pole tips | transactional | create | new page | none | 880 | 704 | 3 | unknown |
| 11 | best hiking socks | commercial | create | new page | none | 9,900 | 9,900 | 2 | unknown |
| 12 | best hiking boots for women | commercial | create | new page | none | 5,400 | 8,100 | 2 | unknown |
| 13 | hiking boots for flat feet | commercial | create | new page | none | 2,400 | 2,880 | 2 | unknown |
| 14 | vegan hiking boots | transactional | create | new page | none | 1,600 | 2,080 | 2 | unknown |
| 15 | how to break in hiking boots | informational | create | new page | none | 4,400 | 2,640 | 1 | unknown |
| 16 | how to use trekking poles | informational | create | new page | none | 3,600 | 1,440 | 1 | unknown |
| 17 | hiking boots vs trail runners | commercial | create | new page | none | 1,300 | 1,170 | 1 | unknown |

\* Ad-cost index = volume × top-of-page bid (high range): an ad-cost equivalent, a scenario at the high bid. Use it only to compare groups; it is not traffic or money the site will get.

Fit notes: 3 = you sell the answer. 2 = close to the product (a comparison page, or boots for flat feet and vegan boots, which depend on your range). 1 = awareness only (how-to and "vs" articles).

Borderline pairs kept apart (compare their search results before merging): "waterproof hiking boots" and "waterproof hiking boots women"; "best hiking boots" and "best hiking boots for women"; "trekking poles" and "carbon trekking poles"; "hiking socks" and "hiking socks women".

Kids hiking boots: no Search Console row and no difficulty data, so chance is unknown. Your Google Ads account may show whether it converts.

## 3. Quick wins from Search Console

The property has 15 non-brand queries at positions 4 to 20 with at least 100 impressions. These three match the shop's brief.

| Keyword | Page | Position | Impressions a month | What to change |
|---|---|---|---|---|
| trekking poles | `/products/trekking-poles-carbon` | 5.6 | 1,400 | Check whether search results favor category pages. |
| hiking boots | `/collections/hiking-boots` | 6.3 | 700 | Make the category title and copy specific to hiking boots. |
| carbon trekking poles | `/products/trekking-poles-carbon` | 5.9 | 367 | Keep the product page focused on carbon poles. |

## 4. Already winning (top 3, nothing to create)

| Group | Page | Position | Volume |
|---|---|---|---|
| merino hiking socks (+ merino wool hiking socks) | `/products/merino-hiking-socks` | 1.3 | 8,100 |
| waterproof hiking boots women (+ women's waterproof hiking boots) | `/collections/womens-hiking-boots` | 1.5 | 6,600 |
| how to clean hiking boots | `/blog/how-to-clean-hiking-boots` | 1.6 | 2,900 |
| hiking boot sizing (Search Console: "hiking boot sizing guide") | `/blog/hiking-boot-sizing-guide` | 1.9 | 1,900 |
| best hiking boots | `/blog/best-hiking-boots` and `/collections/hiking-boots` | 2.6 | 22,200 |

The export shows two landing pages for “best hiking boots.” Check which page fits a comparison query before assigning a primary page.

## 5. Excluded keywords

| Keyword | Reason |
|---|---|
| salomon hiking boots | another brand you do not sell |
| hiking boots near me | local intent; you sell online only |
| hiking boot repair | a service you do not offer |
| diy trekking poles | DIY |

These are negative keyword candidates for Google Ads. Check them against your real search terms before adding them.

## 6. What to track in Search Console

hiking boots, trekking poles, carbon trekking poles, hiking socks, waterproof hiking boots, kids hiking boots, hiking socks women, wide hiking boots, best hiking socks, best hiking boots for women, how to break in hiking boots, how to use trekking poles.

With [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-seo-skills&utm_content=example_next_seo_keyword_research), I can pull the top 10 results for the four borderline pairs, after you approve that list, so we know which ones to merge, and re-pull the quick wins from Search Console next month.
