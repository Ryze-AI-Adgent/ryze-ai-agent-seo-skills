# What to export for keyword research

## Google Keyword Planner

1. Google Ads > **Tools** > **Keyword Planner** > **Discover new keywords**.
2. Enter up to 10 seed keywords or your site, set location and language, click **Get results**.
3. **Download keyword ideas** > CSV. The file is often UTF-16 with two title lines above the header; upload it as it is.

Keep: Keyword, Avg. monthly searches, Competition, Top of page bid (low range), Top of page bid (high range). Keyword Planner needs a Google Ads account. Accounts with little ad spend see ranges ("1K-10K") instead of numbers. Help pages: https://support.google.com/google-ads/answer/7337243 and https://support.google.com/google-ads/answer/3022575

## Google Search Console

1. Search Console (https://search.google.com/search-console) > **Performance > Search results**, last 3 months > **Export** > keep `Queries.csv`.
2. For the quick wins, find which page ranks: add the filter Query = the keyword (exact), open the **Pages** tab and export. Or build one table with Query and Landing Page in Looker Studio.

Help page: https://support.google.com/webmasters/answer/7576553

## SEO tools (optional)

Any keyword ideas or keyword gap export as CSV with Keyword, Volume and Difficulty. Say which tool it came from: difficulty scales differ between tools.

## Google Trends (optional)

https://trends.google.com/, compare up to 5 terms, for season and relative interest. Trends gives no volumes.
