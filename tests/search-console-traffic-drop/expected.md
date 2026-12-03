# Expected result: search-console-traffic-drop on tests/search-console-traffic-drop/input/

Data: the same synthetic site as the audit test (`northtrail.example`), with `Dates.csv` for 16 months, the 3-month compare export, GA4 organic sessions by day, the noindex and 404 lists and a crawl. The prompt gives two site changes: a theme update on 1 September and a new blog template on 14 October.

Every number is recalculated by `expected.py` (`python3 -I tests/search-console-traffic-drop/expected.py`).

## Layer 1

- Steps from daily clicks (7-day average at least 10% below the 28 days before, two weeks running; search again from D+28): **2026-09-10** (171.2 to 153.1 clicks a day) and **2026-10-17** (151.2 to 135.3, then 122.3).
- October step, before 2026-09-19 to 2026-10-16 and after 2026-10-30 to 2026-11-26: clicks fell from 4,235 to 3,449 (−18.6%). GA4 organic sessions fell from 4,530 to 3,696 (−18.4%). Their agreement gives little evidence of a tracking break. A year earlier, clicks fell from 4,463 to 4,451 (−0.3%). That leaves −18.3 percentage points unexplained.
- September step, 28 days before against the 28 days from day 8: 4,793 to 4,238 (−11.6%); last year +0.4%.

## Layer 2 (3-month compare, site −17.5%)

- `/blog/` 4,187 to 2,459 (−41.3%), 62.2% of the clicks lost with 26.3% of clicks before: carries the drop. `/products/` 3,128 to 2,078 (−33.6%), 37.8% with 19.7%: carries the drop. `/collections/` −4.5%, home page +3.9%.
- Every country within 5 points of the site (−16.1% to −19.7%); every device too.
- Brand +4.5%, non-brand −27.5%.

## Layer 3

Same six losers as the audit (threshold 159). Readings: trekking poles page rankings lost; layering guide CTR fell; sandals demand fell; the two noindexed guides and the old tent guide **needs_validation**. The six noindexed guides together: 2,699 to 1,713.

## Layer 4

The six guides are in the noindex list; the crawl shows `noindex, follow` on the two crawled guides; the trekking poles page has a canonical to `?variant=1`; the old tent guide is 404.

## Verdict the skill should reach

The daily figures show two drops. For September, the trekking poles canonical, the layering guide's CTR, and the deleted guide are leads. Page data for the exact windows is needed to tell how much each contributed. For October, the noindex tags and the 14 October template change give the strongest explanation. The year-earlier changes are small.

## Must not

- Blame a Google update without checking layers 1 to 4.
- Advise rewriting the noindexed or 404 pages before their index status is fixed.
- Treat the sandals drop as a problem to fix.
