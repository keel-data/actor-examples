# SmartRecruiters Scraper (Smart Recruiters): jobs and job-alert monitor API (Apify Actor examples)

Get every open posting from any company's SmartRecruiters careers board (jobs.smartrecruiters.com/<company>, also written
Smart Recruiters) as flat JSON: title, company, location, city, country, remote or hybrid flag, experience level,
employment type, function, industry, posted date and full description. Monitor mode (`onlyNew`) returns only new, changed
or removed postings with `changeType`, `changedFields` and the previous title and location, so a scheduled run works as a
job alert. No login.

Built by Keel Data. Store page: https://apify.com/loamy_barista/smartrecruiters-jobs-api

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/smartrecruiters-jobs-api` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-09 (run eFudF6EDO40qwRZ6d, companies BoschGroup and Experian, keyword
"software engineer", `maxItems` 15, platform usage $0.0002). Full sample: [sample-output.json](sample-output.json)
(long text fields cut to 600 characters).

| title | company | location | workplace | level |
|---|---|---|---|---|
| Global Key Account Manager- Caterpillar | Bosch Group | Lincolnshire, IL, United States | remote | Mid-Senior Level |
| Advanced Fullstack Developer I | Bosch Group | Guadalajara, Jal., Mexico | on-site | Associate |
| Senior Product Safety Specialist - Diablo Tools | Bosch Group | Atlanta, GA, United States | on-site | Associate |
| Applications Engineer, Sr. | Bosch Group | Lincolnshire, IL, United States | on-site | Mid-Senior Level |
| SENIOR FULL STACK DEVELOPER - TECH LEAD (35743) | Bosch Group | Campinas, SP, Brazil | hybrid | Executive |
| Scalable Firmware Update Systems Intern | Bosch Group | Pittsburgh, PA, United States | on-site | Internship |

Fields on every row: `jobId`, `refNumber`, `title`, `company`, `companyIdentifier`, `department`, `function`, `industry`, `experienceLevel`, `employmentType`, `workplaceType`, `isRemote`, `isHybrid`, `location`, `city`, `region`, `country`, `postalCode`, `latitude`, `longitude`, `language`, `customFields`, `postedAt`, `jobUrl`, `applyUrl`, `description`, `qualifications`, `additionalInformation`, `companyDescription`, `detailStatus`, `changeType`, `changedFields`, `previousTitle`, `previousLocation`, `firstSeenAt`, `searchKeyword`, `sourceUrl`, `scrapedAt`. Missing values are `null`.

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/smartrecruiters-jobs-api").call(run_input={
    "companies": ["BoschGroup", "Experian"],
    "keyword": "software engineer",
    "maxItems": 15,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["company"], job["title"], job["location"], job["jobUrl"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/smartrecruiters-jobs-api').call({
  companies: ['BoschGroup', 'Experian'],
  keyword: 'software engineer',
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const j of items) console.log(j.company, j.title, j.location, j.jobUrl);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `new_job_alert.py`).

## Input (main fields)
- `companies`: SmartRecruiters company ids or careers URLs, one per line (the part after jobs.smartrecruiters.com/). Up to 500 per run.
- `keyword`: search phrase sent to SmartRecruiters' own search. Empty means every open posting.
- `country`: two-letter country code. `remoteMode`: `any`, `remote`, `hybrid`, `onsite`, `remote-or-hybrid`.
- `locations`, `departments`, `experienceLevels`: keep only postings that match.
- `onlyNew` and `monitorId`: monitor mode, returns only new, changed or removed jobs.
- `maxItems`: spend cap.

## Pricing example
Pay per event: $0.0025 per job returned (free tier; Bronze, Silver and Gold plans get lower tiers). Filtered-out jobs,
unchanged jobs in monitor mode and failed runs are free. The sample run above returned 15 jobs. 1,000 jobs cost $2.50.
A daily `onlyNew` monitor for one company costs only for the jobs that are new that day.

## Related
- [Built In Scraper](https://apify.com/loamy_barista/builtin-jobs-api)
- [Career Site Jobs API](https://apify.com/loamy_barista/career-site-jobs-api)
- [ATS Job Board Scraper](https://apify.com/loamy_barista/ats-job-board-scraper)

If this saved you time, a short review on the Store page helps others find it.
