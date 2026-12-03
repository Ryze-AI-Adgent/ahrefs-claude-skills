# Export guide

The column names below come from the sample exports. Match your columns by what they mean.

## Export from Ahrefs

1. Open the report below and set the relevant filters.
2. Click **Export** in the report toolbar. Check the three-dot menu if the button is hidden.
3. Select all available rows and download the CSV.

Ahrefs' help page on exporting: https://help.ahrefs.com/en/articles/4934988-how-can-we-export-an-ahrefs-report

## File 1. Content Gap (needed)

**Path:** Competitive Analysis (top menu) > Content Gap, with "Keywords" selected. Enter your domain as the target and 2 to 4 competitors, then "Show keyword opportunities". Ahrefs' help: https://help.ahrefs.com/en/articles/9025740-how-to-use-content-gap-to-find-keyword-ideas-from-competitor-websites
**Filters:** none needed; export all rows. The skill does the cleaning and shows what it removed.

| Column (sample file) | Why |
|---|---|
| Keyword | the row |
| Intents | page type and local intent |
| Volume | topic size, minimum 50 |
| KD | tiers, against your reachable KD |
| CPC | shown for reference only |
| Parent topic | groups rows into topics |
| One column per domain (your domain and each competitor), holding the position | your current position and the number of competitors in the top 10 |

## Sanity checks

- Your own domain has a position column; without it gaps cannot be told from pages you already have.
- One country per export.
- If a competitor you expect has no column, say which before the check.

## Search Console export (optional file 2)

Search Console > Performance > Search results. Set the date range, open the Queries tab, then Export > Download CSV. Google's help page for the Performance report: https://support.google.com/webmasters/answer/7576553
