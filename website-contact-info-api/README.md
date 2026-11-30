# Website Contact Info API: business emails, phones and social pages from company sites (Apify Actor examples)

Give it company websites and get back the business contact details published on them: general emails, phone numbers,
social pages, the contact page link and the postal address, as one flat JSON row per site. It reads the home page plus
the contact, imprint, support and location pages it finds, with no browser. Monitor mode (`onlyNew`) returns only sites
whose contacts changed, so a weekly schedule is a change alert. Personal-looking emails are dropped and counted in
`personalEmailsDropped`; only company-level details are returned.

Built by Keel Data. Store page: https://apify.com/loamy_barista/website-contact-info-api

## Sample output
Real output from a platform run on 2026-11-30 (4 sites, up to 5 pages each, finished in 5 s). Full sample:
[sample-output.json](sample-output.json).

| Domain | Primary email | Primary phone | Social pages | Pages read |
|---|---|---|---|---|
| apify.com | hello@apify.com | - | 3 | 4 |
| squarespace.com | support@squarespace.com | - | 4 | 5 |
| mailchimp.com | - | +18003155939 | 6 | 5 |
| hubspot.com | - | +18884827768 | 6 | 5 |

```json
{
  "inputUrl": "https://apify.com/",
  "url": "https://apify.com/",
  "domain": "apify.com",
  "status": "ok",
  "error": null,
  "httpStatus": 200,
  "companyName": "Apify",
  "primaryEmail": "hello@apify.com",
  "emails": "hello@apify.com; support@apify.com",
  "emailCount": 2,
  "primaryPhone": null,
  "phones": null,
  "phoneCount": 0,
  "linkedin": "https://www.linkedin.com/company/apify",
  "facebook": null,
  "instagram": null,
  "twitter": null,
  "youtube": null,
  "tiktok": "https://www.tiktok.com/@apifytech",
  "pinterest": null,
  "github": "https://github.com/apify",
  "socialCount": 3,
  "contactPageUrl": "https://apify.com/contact",
  "hasContactForm": true,
  "address": "Na Příkopě 959/27, Prague, 11000, CZ",
  "pagesScanned": 4,
  "pageUrls": "https://apify.com/ https://apify.com/contact https://apify.com/contact-sales https://apify.com/about",
  "personalEmailsDropped": 0,
  "changeType": null,
  "scrapedAt": "2026-11-30T23:09:27.588073Z"
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/website-contact-info-api").call(run_input={
    "websites": ["apify.com", "hubspot.com"],
    "maxPagesPerSite": 5,
})
for site in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(site["domain"], site["primaryEmail"], site["primaryPhone"], site["linkedin"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/website-contact-info-api').call({
  websites: ['apify.com', 'hubspot.com'],
  maxPagesPerSite: 5,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach(s => console.log(s.domain, s.primaryEmail, s.primaryPhone, s.linkedin));
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `contact_change_alert.py` for monitor mode).

## Use cases
- Lead enrichment: add a company email, phone and LinkedIn page to a list of domains you already have.
- Change alerts: schedule with `onlyNew: true` and a `monitorId`; each run returns only sites whose contacts changed.
- AI agents and CRMs: one call turns a domain into structured company contact data.
- Directory cleanup: find stale or missing contact details across a list of business sites.

## Input (main fields)
- `websites`: domains or URLs, one per line (also accepted as `startUrls`, `urls` or `domains`).
- `maxPagesPerSite`: pages read per site, 1 to 10 (price is per site, not per page).
- `maxItems`: cap on charged websites.
- `onlyNew` and `monitorId`: monitor mode.

## Pricing example
Pay per result: $0.004 per website with contacts found. 100 websites cost $0.40. Failed sites and sites with nothing
found are free. The 4-site run above cost $0.00014 in platform usage.

## Use from AI agents
Works through Apify's hosted MCP server (https://mcp.apify.com). Minimal call:
`{"websites": ["example.com"]}`.

## Notes
Reads public company web pages for business contact details only. No logins, no personal profiles; personal-looking
emails are dropped.

## Related
- [Website Tech Stack Detector](https://apify.com/loamy_barista/website-tech-stack-detector) to profile the same domains
- [URL to Markdown API](https://apify.com/loamy_barista/url-to-markdown) for page text
- [Google Maps Places API](https://apify.com/loamy_barista/google-maps-places-api) to find the businesses first

If this saved you time, a short review on the Store page helps others find it.
