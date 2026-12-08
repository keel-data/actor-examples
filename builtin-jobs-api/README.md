# Built In Scraper (BuiltIn): jobs, salary and new-job monitor API (Apify Actor examples)

Get job postings from Built In (builtin.com, also written BuiltIn) as flat JSON: title, company, location, remote or
hybrid flag, salary range as numbers, experience level, industries, top skills, summary and full description. Monitor
mode (`onlyNew`) returns only new or changed postings, with `changeType`, `changedFields` and the previous title and
salary, so a scheduled run works as a job alert.

Built by Keel Data. Store page: https://apify.com/loamy_barista/builtin-jobs-api

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/builtin-jobs-api` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-08 (run 06wWWSZMWe8tjGfUh, search "data engineer", remote only, `maxItems` 15,
platform usage $0.00005). Full sample: [sample-output.json](sample-output.json) (descriptions cut to 600 characters).

| title | company | location | salary (USD, per year) | level |
|---|---|---|---|---|
| Data Engineer - Remote | Optum | Minnetonka, MN, USA | 72800-130000 USD | Mid level |
| Data Engineer | BAE Systems, Inc. | Fort Walton Beach, FL, USA | 79370-134929 USD | Senior level |
| Sales Compensation Systems & Data Engineer | Block | null | 123000-223000 USD | Senior level |
| Data Analytics Engineer | Coinbase | USA | 117385-138100 USD | Junior |
| Senior Data Engineer - Remote | Optum | Minnetonka, MN, USA | 91700-163700 USD | Senior level |
| Director, Data Integration Engineer | Pfizer | null | 177000-294000 USD | Senior level |
Fields on every row: `jobId`, `jobUrl`, `title`, `companyName`, `companyUrl`, `workplaceType`, `isRemote`, `location`,
`locations`, `city`, `region`, `country`, `salaryText`, `salaryMin`, `salaryMax`, `salaryCurrency`, `salaryPeriod`,
`experienceLevel`, `employmentType`, `industries`, `topSkills`, `summary`, `description`, `benefits`, `postedDate`,
`validThrough`, `changeType`, `changedFields`, `previousTitle`, `previousSalaryText`, `scrapedAt`. Missing values are `null`.

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/builtin-jobs-api").call(run_input={
    "searchQueries": ["data engineer"],
    "remoteMode": "remote",
    "maxItems": 15,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["companyName"], job["title"], job["salaryMin"], job["salaryMax"], job["jobUrl"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/builtin-jobs-api').call({
  searchQueries: ['data engineer'],
  remoteMode: 'remote',
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const j of items) console.log(j.companyName, j.title, j.salaryMin, j.salaryMax, j.jobUrl);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `new_job_alert.py`).

## Input (main fields)
- `searchQueries`: search words as typed in Built In's search box, one per line.
- `location`: city, state, country or `Remote`. Empty means United States.
- `remoteMode`: `any`, `remote`, `hybrid`, `office`, `remote-or-hybrid`.
- `category`, `experienceLevel`, `datePosted`: Built In's own filters.
- `startUrls`: scrape specific Built In search, category or company pages instead.
- `titleInclude`, `titleExclude`, `companyExclude`, `salaryOnly`: keep only the rows you want.
- `onlyNew` and `monitorId`: monitor mode, returns only new or changed jobs.
- `maxItems`: spend cap.

## Pricing example
Pay per event: $0.0008 per job returned. Filtered-out jobs, unchanged jobs in monitor mode and failed runs are free.
The sample run above returned 15 jobs (about $0.012). 1,000 jobs cost $0.80. A daily `onlyNew` monitor for one search
costs only for the jobs that are new that day.

## Related
- [SmartRecruiters Scraper](https://apify.com/loamy_barista/smartrecruiters-jobs-api)
- [Career Site Jobs API](https://apify.com/loamy_barista/career-site-jobs-api)
- [ATS Job Board Scraper](https://apify.com/loamy_barista/ats-job-board-scraper)

If this saved you time, a short review on the Store page helps others find it.
