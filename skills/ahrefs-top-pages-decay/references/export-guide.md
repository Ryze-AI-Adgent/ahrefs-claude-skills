# Export guide

The column names below come from the sample exports. Match your columns by what they mean.

## Export from Ahrefs

1. Open the report below and set the relevant filters.
2. Click **Export** in the report toolbar. Check the three-dot menu if the button is hidden.
3. Select all available rows and download the CSV.

Ahrefs' help page on exporting: https://help.ahrefs.com/en/articles/4934988-how-can-we-export-an-ahrefs-report

## File 1. Top pages, compare mode (needed)

**Path:** Site Explorer > enter your domain > Top pages. Turn on the comparison with an earlier date (Ahrefs' guide to Top pages: https://ahrefs.com/academy/how-to-use-ahrefs/site-explorer/top-pages). Export all pages.

| Column (sample file) | Why |
|---|---|
| URL | the row; matched with Search Console |
| Current traffic, Previous traffic | status (an Ahrefs estimate) |
| Traffic change | cross-check; the skill recomputes it |
| Current keywords, Previous keywords | lost long tail |
| Top keyword | two pages for one keyword |
| Current top keyword position, Previous top keyword position | ranking loss |
| Referring domains | which page to keep when merging |

## File 2. Search Console pages, two periods (strongly advised)

Search Console > Performance > Search results > Pages. In the date filter choose Compare and choose two equal periods ending on the Ahrefs comparison dates, then Export > Download CSV. Google's help page: https://support.google.com/webmasters/answer/7576553

| Column (sample file) | Why |
|---|---|
| Page | matched with the Ahrefs URL |
| Current Clicks, Previous Clicks | confirmed, partly or not confirmed |
| Current Impressions, Previous Impressions | less demand against fewer clicks at the same rank |
| Current Position, Previous Position | cross-check of the Ahrefs position |

## Sanity checks

- Both files cover the same two periods, or the report says how they differ.
- Check the URL format before joining the files. Confirm any URL variants with the user.
