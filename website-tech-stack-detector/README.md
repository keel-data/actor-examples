# Website Tech Stack Detector API: detect website technology (Apify Actor examples)

Give it a list of domains and get each site's technology stack as one flat JSON row: CMS, ecommerce platform,
analytics, ad pixels, tag manager, JavaScript framework, CDN, hosting, web server, payments, chat and consent banner.
It reads only the public home page and response headers, with an `evidence` field that says why each technology was
reported. Monitor mode returns only the sites whose stack changed since the last run.

Built by Keel Data. Store page: https://apify.com/loamy_barista/website-tech-stack-detector

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/website-tech-stack-detector` as a remote MCP server URL in any MCP client.

**Start with a ready-made example:**
- [Detect the tech stack of competitor websites](https://apify.com/loamy_barista/website-tech-stack-detector/examples/detect-the-tech-stack-of-competitor-websites)
- [Which sites in my lead list run a given ecommerce platform](https://apify.com/loamy_barista/website-tech-stack-detector/examples/find-shopify-and-woocommerce-stores-in-a-lead-list)
- [Weekly alert: a competitor changed its tech stack](https://apify.com/loamy_barista/website-tech-stack-detector/examples/weekly-alert-when-a-competitor-changes-its-tech-stack)

## Sample output
Real output from a platform run on 2026-12-05 (run R67NsF5KKtONqAoup, default demo input of 4 sites, usage $0.00036).
Full sample: [sample-output.json](sample-output.json).

| domain | status | technologies |
|---|---|---|
| vercel.com | ok | Next.js, React, Tailwind CSS, Vercel |
| apify.com | ok | Google Tag Manager, HubSpot, Next.js, React, Amazon CloudFront, Intercom |
| wordpress.org | ok | WordPress, Google Tag Manager, Nginx, PHP |
| allbirds.com | ok | Shopify, Microsoft Clarity, Google Tag Manager, Attentive, Swiper, Tailwind CSS, Cloudflare |

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/website-tech-stack-detector").call(run_input={
    "websites": ["apify.com", "allbirds.com", "wordpress.org"],
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["domain"], row["status"], row.get("technologies"))
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/website-tech-stack-detector').call({
  websites: ['apify.com', 'allbirds.com', 'wordpress.org'],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) console.log(row.domain, row.status, row.technologies);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `find_platform.py`).

## Input (main fields)
- `websites`: domains or URLs, one per line (also `urls`, `domains`, `startUrls`). Empty runs a 4-site demo.
- `onlyNew` and `monitorId`: monitor mode, returns only new or changed stacks.
- `maxItems`: spend cap. `respectRobotsTxt` (default true), `includeFailedSites` (default true).

## Pricing example
Pay per event: $0.007 per site analyzed. Failed sites (DNS error, timeout, bot wall, robots.txt) are free. In monitor
mode unchanged sites are free. 1,000 sites cost $7.00. The demo run above cost $0.00036 in platform usage.

## Related
- [Website Contact Info API](https://apify.com/loamy_barista/website-contact-info-api)
- [Dataset Merge and Dedupe](https://apify.com/loamy_barista/dataset-merge-dedupe)
- [URL to Markdown](https://apify.com/loamy_barista/url-to-markdown)

If this saved you time, a short review on the Store page helps others find it.
