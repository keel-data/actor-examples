# Remote jobs API: Himalayas, Remote OK, We Work Remotely, Jobicy and Arbeitnow (Apify Actor examples)

One call returns remote job postings from five public job boards as one flat, de-duplicated JSON list: title, company,
source, location restrictions, salary where published, posted date and apply URL. It reads each board's public API or
feed, so no proxies and no login. Every row carries the source name and a link back to the board, as the boards ask.

Built by Keel Data. Store page: https://apify.com/loamy_barista/remote-jobs-aggregator

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/remote-jobs-aggregator` as a remote MCP server URL in any MCP client; the Actor then appears as one tool.

**Start with a ready-made example:**
- [Daily alert: new remote Python jobs](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/daily-remote-python-jobs-alert)
- [All remote jobs posted in the last 7 days](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/remote-jobs-posted-this-week)
- [Remote data analyst and data engineer jobs](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/remote-data-analyst-and-data-engineer-jobs)

## Sample output
Real output from a platform run on 2026-12-02 (input: keywords "engineer", maxAgeDays 14, maxItems 40; descriptions
shortened here). The run returned 40 jobs: Himalayas 17, Remote OK 7, Jobicy 6, Arbeitnow 5, We Work Remotely 5.
Full sample: [sample-output.json](sample-output.json).

```json
{
  "jobId": "himalayas:https://himalayas.app/companies/keystone-experts-and-engineers/jobs/mechanical-electrical-engineer-9395121310",
  "title": "Mechanical / Electrical Engineer",
  "company": "Keystone Experts and Engineers",
  "source": "Himalayas",
  "sourceUrl": "https://himalayas.app/companies/keystone-experts-and-engineers/jobs/mechanical-electrical-engineer-9395121310?utm_source=api",
  "applyUrl": "https://himalayas.app/companies/keystone-experts-and-engineers/jobs/mechanical-electrical-engineer-9395121310?utm_source=api",
  "category": "Forensic-Engineer, Mechanical-Engineer, Electrical-Engineer, Forensic-Investigator, Professional-Engineer-(PE), Electromechanical-Engineer, Mechanical-and-Electrical-Engineering",
  "tags": null,
  "employmentType": "Contractor",
  "seniority": "Mid-level",
  "locationRestrictions": "United States",
  "salaryMin": null,
  "salaryMax": null,
  "salaryCurrency": null,
  "postedAt": "2026-12-02T16:52:46Z",
  "companyLogo": null,
  "descriptionText": "When answers matter most, Keystone Experts & Engineers deliver. Keystone specializes in forensic engineering and investigative services for commercial and residential structures, vehicles, and product",
  "dedupKey": "keystone-experts-and-engineers-mechanical-electrical-engineer",
  "scrapedAt": "2026-12-02T23:10:51.873232Z"
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/remote-jobs-aggregator").call(run_input={
    "keywords": ["engineer"],
    "maxAgeDays": 14,
    "maxItems": 40,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["source"], job["company"], job["title"], job["applyUrl"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/remote-jobs-aggregator').call({
  keywords: ['engineer'],
  maxAgeDays: 14,
  maxItems: 40,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `monitor_daily.py`).

## Ready-made task examples
Open one on the Store, check the input, click Start:
- [Daily alert: new remote Python jobs](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/daily-remote-python-jobs-alert)
- [All remote jobs posted in the last 7 days](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/remote-jobs-posted-this-week)
- [Remote data analyst and data engineer jobs](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/remote-data-analyst-and-data-engineer-jobs)
- [Remote product design and UX jobs](https://apify.com/loamy_barista/remote-jobs-aggregator/examples/remote-design-and-ux-jobs)

## Input (main fields)
- `keywords`, `excludeKeywords`: keep or drop jobs by words in the title, category or tags.
- `sources`: any of himalayas, remoteok, weworkremotely, jobicy, arbeitnow (default all five).
- `maxAgeDays`: drop jobs older than this.
- `onlyNew` and `monitorId`: monitor mode, only new or changed jobs on each scheduled run.
- `dedupe`: remove cross-source duplicates (on by default).
- `maxItems`: spend cap; sources are read round-robin so a capped run still covers every board.

## Pricing example
Pay per result: $0.0014 per job. 1,000 jobs cost $1.40. The run above (40 jobs) costs $0.056. Set `maxItems` to cap spend.

## Use from AI agents
The Actor works through Apify's hosted MCP server (https://mcp.apify.com). Minimal call:
`{"keywords": ["python"], "maxItems": 20}`.

## Sources and attribution
Himalayas, Remote OK, We Work Remotely, Jobicy and Arbeitnow are credited in every row (`source`, `sourceUrl`). Apply
links go to the original posting.

## Related
- [Greenhouse, Lever and Ashby Jobs API](https://apify.com/loamy_barista/ats-job-board-scraper)
- [Shopify Products JSON Scraper](https://apify.com/loamy_barista/shopify-store-products)

If this saved you time, a short review on the Store page helps others find it.
