# What to export for the indexing check

Menu names change from time to time. If a path below is out of date, look for the same report name in Search Console Help.

## 1. Why pages aren't indexed (required)

Search Console (https://search.google.com/search-console) > **Indexing > Pages** > scroll to **Why pages aren't indexed** > **Export**. The table has Reason, Source, Validation and Pages. Help page: https://support.google.com/webmasters/answer/7440203

## 2. URL list per reason (required)

In the same table, click a reason, then **Export**. You get URL and Last crawled. Do it for: noindex, Not found (404), Soft 404, Server error (5xx), Crawled - currently not indexed, Discovered - currently not indexed, and the duplicate canonical reasons. Google shows at most 1,000 example URLs per reason.

## 3. Pages with clicks (recommended)

**Performance > Search results** > date filter > **Compare** > "Compare last 3 months to previous period" > tick all four metrics > **Export** > keep `Pages.csv`. This shows which non-indexed URLs used to bring clicks. Help page: https://support.google.com/webmasters/answer/7576553

## 4. Sitemap URLs (recommended)

Open your sitemap (often `/sitemap.xml`, listed in **Indexing > Sitemaps**) and save the list of URLs, or export it from your CMS or a crawler. One URL per row is enough.

## URL Inspection

**URL Inspection** (search bar at the top of Search Console) shows one URL at a time: whether it is on Google, the canonical Google chose, and the last crawl. It has a daily limit, so inspect only the pages the skill lists (at most 10). Help page: https://support.google.com/webmasters/answer/9012289
