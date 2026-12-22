# Secretary of State Business Search (KYB): Entity Status Monitor (Apify Actor examples)

Search US state business registries (Colorado, New York, Connecticut, Oregon) for entity name, entity ID, status, type,
registration date and principal city, as flat JSON from each state's public open-data portal (Socrata). Three modes: name
search, a `STATE:ID` watchlist, and new registrations in the last N days. Monitor mode (`onlyNew`) returns only new, changed
(with `changedFields`, `previousStatus`, `previousName`) and removed entities since your last run, so a daily KYB check on a
vendor list returns a row only when something changed. Business fields only: no registered agent, officer or street-address
fields. No key, no proxy, no login.

Built by Keel Data. Store page: https://apify.com/loamy_barista/us-business-registry-kyb-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/us-business-registry-kyb-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-22 (run PhEvhymPXqEyiaw75, default input: new registrations in the last 7 days,
92 rows returned, platform usage $0.0003). Rows per state: CO 20, CT 20, NY 20, OR 20, TX 12.
First 10 rows with all fields: [sample-output.json](sample-output.json). First 8 rows:

| State | Entity | Type | Status | Registered | City |
|---|---|---|---|---|---|
| CO | SUMMIT CREST LLC | Domestic Limited Liability Company | Good Standing | 2026-12-22 | NORWOOD |
| CO | Satorex Abrasives Inc | Domestic Profit Corporation | Good Standing | 2026-12-22 | DENVER |
| CO | Halvino LLC | Domestic Limited Liability Company | Good Standing | 2026-12-22 | Denver |
| CO | Dalian Yisen Logistics Equipment Manufacturing Co Ltd | Domestic Profit Corporation | Good Standing | 2026-12-22 | Denver |
| CO | Jervona LLC | Domestic Limited Liability Company | Good Standing | 2026-12-22 | Boulder |
| CO | Tamarack Commerce Inc | Domestic Profit Corporation | Good Standing | 2026-12-22 | DENVER |
| CO | Kalvina LLC | Domestic Limited Liability Company | Good Standing | 2026-12-22 | Aurora |
| CO | StarPower Inc. | Domestic Nonprofit Corporation | Good Standing | 2026-12-22 | Aspen |

Sources: data.colorado.gov, data.ny.gov, data.ct.gov and data.oregon.gov (state open-data portals).

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/us-business-registry-kyb-monitor").call(run_input={
    "states": ["CO", "NY", "CT", "OR"],
    "registeredWithinDays": 7,
    "maxResultsPerState": 25,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["state"], row["entityName"], row["status"], row["registrationDate"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/us-business-registry-kyb-monitor').call({
  states: ['CO', 'NY', 'CT', 'OR'],
  registeredWithinDays: 7,
  maxResultsPerState: 25,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const e of items) console.log(e.state, e.entityName, e.status, e.registrationDate);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `vendor_status_watchlist.py`).

## Vendor status watchlist (KYB alert)
Give `entityIds` as `STATE:ID` pairs (for example `CO:20268504693`), set `onlyNew` to true and a `monitorId`. The first run
returns the current record for each id; every later run returns a row only when the name or status changed, with
`previousStatus` and `changedFields`, or when an id disappears from an active-only list. See
[examples/vendor_status_watchlist.py](examples/vendor_status_watchlist.py).

## Pricing example
Pay per result: $0.003 per entity record, $3 per 1,000, with Apify plan discounts. Unchanged entities in monitor mode, empty
runs and failed runs are free. The default run (100 new registrations) costs about $0.30 at list price. The sample run above
used $0.0001 in platform usage.

## Task examples
- [KYB alerts: vendor entity status watchlist](https://apify.com/loamy_barista/us-business-registry-kyb-monitor/examples/kyb-vendor-status-watchlist-alerts)
- [New LLC and corporation registrations, last 7 days](https://apify.com/loamy_barista/us-business-registry-kyb-monitor/examples/new-business-registrations-last-7-days)

## Pairs well with
[website-contact-info-api](../website-contact-info-api/) for the company website's public contact page, and [ted-europa-tenders-monitor](../ted-europa-tenders-monitor/) and [usaspending-awards-monitor](../usaspending-awards-monitor/) for public-procurement counterparties.

Keel Data built this Actor. If it saves you time, a review on the Store page helps others find it.
