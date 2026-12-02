# Career site jobs API: Greenhouse, Lever, Ashby, SmartRecruiters, Recruitee and Personio (Apify Actor examples)

One call reads open jobs straight from company career sites and returns them as flat JSON: title, company, ATS
provider, department, location, remote flag, salary where the employer publishes it, posted date, apply URL and the
description. It reads the official public job-board APIs of six applicant tracking systems, so there are no proxies
and no login. Leave `companies` empty and it searches a built-in directory of 294 employers; pass your own board URLs
or slugs to read specific companies.

Built by Keel Data. Store page: https://apify.com/loamy_barista/career-site-jobs-api

## Sample output
Real output from a platform run on 2026-12-02 (input: keywords "data engineer", remoteOnly true, maxItems 15). The run
returned 15 jobs from Greenhouse, Ashby and Lever employers in 13 seconds; usage was $0.00075 of platform cost. One
row is shown, with the description shortened. Full sample (15 rows): [sample-output.json](sample-output.json).

```json
{
  "jobId": "ashby:openai:2796d32a-9f7c-4008-a2c5-50dd53b0f2fe",
  "title": "Data Engineer, Core Experimentation",
  "company": "openai",
  "companySlug": "openai",
  "atsProvider": "ashby",
  "department": "Applied AI",
  "team": "Applied AI Engineering",
  "location": "Seattle",
  "country": "United States",
  "isRemote": true,
  "workplaceType": "Hybrid",
  "employmentType": "FullTime",
  "experienceLevel": null,
  "salaryMin": 347000,
  "salaryMax": 385000,
  "salaryCurrency": "USD",
  "salaryPeriod": "1 YEAR",
  "postedAt": "2026-10-06T20:36:36.917+00:00",
  "updatedAt": null,
  "applyUrl": "https://jobs.ashbyhq.com/openai/2796d32a-9f7c-4008-a2c5-50dd53b0f2fe/application",
  "jobUrl": "https://jobs.ashbyhq.com/openai/2796d32a-9f7c-4008-a2c5-50dd53b0f2fe",
  "descriptionText": "About the Team\n\nThe Statsig team at OpenAI https://openai.com?utm_source=chatgpt.com builds and operates the experimentation platform that powers product development, measurement, and decision-making across the company. We partner closely with product, engineering, and infrastructure teams to ensure...",
  "changeType": null,
  "scrapedAt": "2026-12-02T23:10:02.373571Z"
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/career-site-jobs-api").call(run_input={
    "keywords": ["data engineer"],
    "remoteOnly": True,
    "maxItems": 15,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["company"], "|", job["title"], "|", job["salaryMin"], "|", job["applyUrl"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/career-site-jobs-api').call({
  keywords: ['data engineer'],
  remoteOnly: true,
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `salary_report.py`).

## Input (main fields)
- `companies`: board URLs, `provider:slug` or bare slugs. Empty = the 294-employer directory.
- `keywords`, `excludeKeywords`, `departments`, `locations`, `excludeLocations`: filters on title, team and place.
- `descriptionKeywords`: keep jobs whose description mentions a word, e.g. python or visa sponsorship.
- `remoteOnly`, `requireSalary`: keep remote jobs or jobs with a published salary.
- `maxItems`: cap on results, so a run stays small and cheap.

## Pricing
Pay per event: $0.0072 per job returned, so 1,000 jobs cost $7.20 (the example run above: 15 jobs, about $0.11).
Empty and failed runs return nothing and cost nothing for results.

## Pairs well with
- [ats-job-board-scraper](../ats-job-board-scraper/): the same engine for Greenhouse, Lever and Ashby boards, with monitor mode and cheaper per-job pricing.
- [remote-jobs-aggregator](../remote-jobs-aggregator/): remote job boards as one de-duplicated list.
- [linkedin-jobs-guest-api](../linkedin-jobs-guest-api/): public LinkedIn postings by keyword and location.

## Use it from an AI agent
The Actor is on the Apify Store, so any agent connected to the Apify MCP server can find it by asking for "jobs from
company career sites" and call it with the same input as above.

If this was useful, a short review on the Store page helps other people find it.
