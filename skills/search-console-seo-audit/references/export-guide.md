# What to export for the Google Search Console SEO audit

Menu names change from time to time. If a path below is out of date, look for the same report name in Search Console Help.

## 1. Performance (required)

1. Open Search Console (https://search.google.com/search-console) and pick the property. Prefer the domain property if you have one.
2. Open **Performance > Search results**.
3. Click the date filter, open the **Compare** tab and pick **Compare last 3 months to previous period**. Click Apply.
4. Tick all four metrics: Total clicks, Total impressions, Average CTR, Average position.
5. Click **Export > Download CSV**. You get a zip. Upload the whole zip, or at least `Queries.csv`, `Pages.csv` and `Dates.csv`.

Columns in a compare export look like `Last 3 months Clicks`, `Previous 3 months Clicks`, and the same for Impressions, CTR and Position. Help page: https://support.google.com/webmasters/answer/7576553

Limits to know:
- Each table keeps at most 1,000 rows.
- Rare queries are hidden for privacy, so `Queries.csv` does not add up to the site total. Site totals come from `Dates.csv`.

## 2. Page indexing (required)

1. Open **Indexing > Pages**.
2. Scroll to **Why pages aren't indexed** and click **Export**. The table has Reason, Source, Validation and Pages.
3. For each reason that matters (noindex, 404, 5xx, soft 404, crawled or discovered but not indexed, duplicate canonical), click the reason and export its URL list (URL, Last crawled).

Help page: https://support.google.com/webmasters/answer/7440203

## 3. Query + page pairs (recommended)

`Queries.csv` and `Pages.csv` are separate tables: they do not say which page shows for which query. To get pairs:
- in **Performance > Search results**, add the filter Query = the query (exact), open the **Pages** tab and export. One small file per query; do it for the top 10 non-brand queries and for every query the audit flags; or
- build one table with the dimensions Query and Landing Page in Looker Studio (Search Console connector), or with the Search Console API.

## 4. Crawl of the top pages (optional, for page checks)

Any crawler export with: URL, status code, indexability, title, meta description, H1, canonical, meta robots and the number of internal links to the page. Crawl at least the top 10 pages by clicks.

## 5. GA4 sessions by source (optional, for AI assistants)

GA4: **Reports > Acquisition > Traffic acquisition**, primary dimension Session source / medium, the same 3 months. Share this report > Download File > CSV.

## 6. Google Ads search terms (optional, for paid search and organic overlap)

Google Ads: **Campaigns > Insights and reports > Search terms**, exactly the same dates as Search Console, download as CSV. Keep Search term, Campaign, Clicks, Cost and Conversions.

## Personal data

Remove names and emails if any appear. Queries can contain personal data in rare cases (for example a person's name searched with your brand); you may delete those rows.
