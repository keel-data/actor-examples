# USAspending Scraper (Awards): federal contract award alerts (Apify Actor examples)

Get new U.S. federal contract, grant and loan awards from USAspending.gov (also written USA Spending) as flat JSON, through
the official USAspending API. Filter by keyword, agency, NAICS, PSC, state and dollar amount. Each row has the recipient
company and UEI, obligated amount, awarding agency and sub-agency, NAICS and PSC codes, place of performance, start and end
dates, days until the contract ends, a recompete-window flag and a link to the award page. Monitor mode returns only awards
you have not seen before, and flags awards whose obligated amount changed. No key, no proxy, no login.

Built by Keel Data. Store page: https://apify.com/loamy_barista/usaspending-awards-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/usaspending-awards-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-10 (run p139VV9K6pu5vHOoh, input: contracts, new awards in the last 7 days,
sorted by amount, 1,000 awards returned; usage $0.0053). First 10 rows with the main fields:
[sample-output.json](sample-output.json).

| awardId | recipient | amount | sub-agency | start | end |
|---|---|---|---|---|---|
| 70B01C27F00000011 | Walsh Federal Llc | $60,000,000 | U.S. Customs and Border Protection | 2026-12-08 | 2029-09-01 |
| 70Z03827FX0000005 | General Electric Company | $59,339,148 | U.S. Coast Guard | 2026-12-07 | 2028-12-31 |
| 80JSC027F0006 | Ross Group Construction Corporatio | $25,270,906 | National Aeronautics and Space Admin | 2026-12-07 | 2029-12-06 |
| 80JSC027F0005 | Conti Federal Services, Llc | $24,823,561 | National Aeronautics and Space Admin | 2026-12-07 | 2029-12-06 |
| 86614327C00001 | Information Systems & Networks Cor | $14,608,466 | Department of Housing and Urban Deve | 2026-12-03 | 2027-06-08 |
| 47QMCB27F000B | Cruise Ventures Llc | $13,078,800 | Federal Acquisition Service | 2026-12-07 | 2027-12-06 |
| 68HE0527F0031 | Aecom Technical Services, Inc. | $11,649,920 | Environmental Protection Agency | 2026-12-04 | 2028-03-13 |
| 7571TE27F80031 | Flexion Inc | $9,788,986 | Office of the Assistant Secretary fo | 2026-12-22 | 2027-12-21 |

Source: USAspending.gov, U.S. Department of the Treasury (public U.S. government data).

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/usaspending-awards-monitor").call(run_input={
    "keywords": ["cybersecurity"],
    "agencies": ["DOD"],
    "minAmount": 1000000,
    "daysBack": 30,
    "maxItems": 100,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["awardId"], row["recipientName"], row["awardAmount"], row["awardingSubAgency"], row["endDate"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/usaspending-awards-monitor').call({
  keywords: ['cybersecurity'],
  agencies: ['DOD'],
  minAmount: 1000000,
  daysBack: 30,
  maxItems: 100,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const a of items) console.log(a.awardId, a.recipientName, a.awardAmount, a.awardingSubAgency, a.endDate);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `daily_award_alert.py`).

## Daily award alert
Set `onlyNew` to true and give the search a `monitorId`. The first run returns the current awards for your filters; every
later run returns only new awards, plus `monitorStatus: "update"` rows (with `previousAmount` and `amountChange`) when a
seen award's obligated amount changes. Already-seen awards are free. See [examples/daily_award_alert.py](examples/daily_award_alert.py).

## Pricing example
Pay per result: $0.0014 per award record, $1.40 per 1,000, with Apify plan discounts. Empty runs, already-seen awards in
monitor mode and failed runs are free. The default run (50 new contract awards, last 7 days) costs about $0.07 at list
price. The 1,000-award sample run above used $0.0053 in platform usage.

## Task examples
- [Daily alert: federal contract awards over $1M](https://apify.com/loamy_barista/usaspending-awards-monitor/examples/federal-contract-awards-over-1m-daily-alert)
- [Government contracts data: new cyber awards, 30 days](https://apify.com/loamy_barista/usaspending-awards-monitor/examples/government-contracts-data-cyber-awards)
- [Government contracts data: IT services awards (NAICS 5415)](https://apify.com/loamy_barista/usaspending-awards-monitor/examples/government-contracts-data-it-services-naics-5415)

## Pairs well with
- [ted-europa-tenders-monitor](../ted-europa-tenders-monitor/): EU public tenders and deadlines, same bid-team buyer.
- [website-contact-info-api](../website-contact-info-api/): business emails and phones from a company website, once you know the winner.
- [url-to-markdown](../url-to-markdown/): turn award or agency pages into Markdown for LLM summaries.

If this saved you time, a short review on the Store page helps other buyers find it.
