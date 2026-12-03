# What to export for the traffic drop diagnosis

Menu names change from time to time. If a path below is out of date, look for the same report name in Search Console Help.

## 1. Daily clicks for 16 months (required)

1. Search Console (https://search.google.com/search-console) > pick the property > **Performance > Search results**.
2. Date filter > **Last 16 months** > Apply. Tick Clicks and Impressions (CTR and Position too, if you like).
3. **Export > Download CSV** and keep `Dates.csv` from the zip.

16 months is the most Search Console keeps. It gives the same weeks of last year for the season check. Help page: https://support.google.com/webmasters/answer/7576553

## 2. Before and after, by page, query, country and device (required)

1. **Performance > Search results** > date filter > **Compare** tab > **Custom**.
2. Set the first range to the 28 days after the drop started (or the latest 28 days) and the second to the 28 days before the drop.
3. Tick all four metrics and **Export > Download CSV**. Keep `Pages.csv`, `Queries.csv`, `Countries.csv` and `Devices.csv`.

If you do not know the date yet, export "Compare last 3 months to previous period" first. The skill finds the date from `Dates.csv` and may ask for the 28-day compare after.

## 3. GA4 organic sessions by day (recommended)

GA4 > **Explore** > blank exploration. Dimension: Date. Metric: Sessions. Filter: Session default channel group exactly matches Organic Search. Range: the same 16 months (GA4 keeps event data for a limited time; use what there is). Export as CSV.

## 4. Page indexing (recommended)

**Indexing > Pages** > **Why pages aren't indexed** > Export. Then open each reason that lists one of your losing pages and export its URL list. Help page: https://support.google.com/webmasters/answer/7440203

## 5. Crawl of the losing pages (optional)

Any crawler export with URL, status code, indexability, canonical, meta robots and title.

## What you can leave out

Rank trackers, backlink tools and traffic estimate tools are optional. The diagnosis runs on Search Console and GA4 alone. Estimates from third-party tools are never shown as your own numbers.
