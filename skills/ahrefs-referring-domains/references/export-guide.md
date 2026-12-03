# Export guide

The column names below come from the sample exports. Match your columns by what they mean.

## Export from Ahrefs

1. Open the report below and set the relevant filters.
2. Click **Export** in the report toolbar. Check the three-dot menu if the button is hidden.
3. Select all available rows and download the CSV.

Ahrefs' help page on exporting: https://help.ahrefs.com/en/articles/4934988-how-can-we-export-an-ahrefs-report

## File 1. Referring domains (needed)

**Path:** Site Explorer > enter your domain > Backlink profile > Referring domains. Include lost domains (an all-time view) so the reclaim list can be built.

| Column (sample file) | Why |
|---|---|
| Domain | the row |
| Domain rating | tiers, reclaim rule (an Ahrefs estimate) |
| Domain traffic | tiers, link farm sign, reclaim rule (an Ahrefs estimate) |
| Linked domains | link farm sign (how many sites the domain links out to) |
| Links to target | sitewide sign |
| Dofollow links | dofollow share, reclaim rule |
| First seen | link velocity by month |
| Last seen | export date if none is given |
| Lost | live or lost, and when |

## Sanity checks

- Check that the report includes lost domains. Without them, the reclaim list is unavailable.
- The export is for the whole domain, not one page.

## Search Console clicks by page (optional file 2)

Search Console > Performance > Search results. Set the date range, open the Pages tab, then Export > Download CSV. Google's help page for the Performance report: https://support.google.com/webmasters/answer/7576553

## Lost backlink destinations (optional file 3)

In Ahrefs Site Explorer, open Backlinks and include lost links. Include the referring page and the destination URL. Use that file to match each lost link to a page in the Search Console export.
