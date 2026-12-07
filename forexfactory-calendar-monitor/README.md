# ForexFactory Scraper (Forex Factory): economic calendar and alert API (Apify Actor examples)

Get the ForexFactory (also written Forex Factory) economic calendar as flat JSON: every event of the week with its
currency, impact level (High, Medium, Low, Holiday), UTC and New York time, forecast, previous value and a numeric
forecast-minus-previous. Monitor mode returns only new or revised events, so a scheduled run works as a data-release
alert. The Actor reads the weekly calendar export that ForexFactory publishes itself (one request per run), not the
website pages.

Built by Keel Data. Store page: https://apify.com/loamy_barista/forexfactory-calendar-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/forexfactory-calendar-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-07 (run GuRoohoaSYISamzi8, input USD, High and Medium impact, `maxItems` 40,
usage $0.00008). Full sample: [sample-output.json](sample-output.json).

| dateUtc | timeUtc | currency | impact | title | forecast | previous |
|---|---|---|---|---|---|---|
| 2026-12-09 | 19:00 | USD | High | FOMC Economic Projections | null | null |
| 2026-12-09 | 19:00 | USD | High | FOMC Statement | null | null |
| 2026-12-09 | 19:00 | USD | High | Federal Funds Rate | 4.25% | 4.00% |
| 2026-12-09 | 19:30 | USD | High | FOMC Press Conference | null | null |
| 2026-12-10 | 13:30 | USD | High | CPI m/m | -0.1% | 0.4% |
| 2026-12-10 | 13:30 | USD | High | CPI y/y | 3.7% | 3.7% |
Fields on every row: `eventKey`, `title`, `currency`, `region`, `impact`, `impactRank`, `isHoliday`, `dateUtc`,
`timeUtc`, `datetimeUtc`, `datetimeNewYork`, `unixTime`, `minutesUntil`, `timing`, `forecast`, `previous`,
`forecastValue`, `previousValue`, `valueUnit`, `forecastMinusPrevious`, `forexFactoryUrl`, `changeType`,
`changedFields`, `oldForecast`, `oldPrevious`, `oldDatetimeUtc`, `oldImpact`, `scrapedAt`. Missing values are `null`.

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/forexfactory-calendar-monitor").call(run_input={
    "currencies": ["USD"],
    "impacts": ["High", "Medium"],
    "maxItems": 40,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["datetimeUtc"], row["currency"], row["impact"], row["title"], row["forecast"], row["previous"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/forexfactory-calendar-monitor').call({
  currencies: ['USD'],
  impacts: ['High', 'Medium'],
  maxItems: 40,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const e of items) console.log(e.datetimeUtc, e.currency, e.impact, e.title, e.forecast, e.previous);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `high_impact_alert.py`).

## Input (main fields)
- `currencies`: 3-letter codes (USD, EUR, GBP, JPY, AUD, NZD, CAD, CHF, CNY). Empty means all.
- `impacts`: High, Medium, Low, Holiday. Empty means all.
- `keywords`: keep events whose title contains one of these words, for example CPI or Non-Farm.
- `upcomingOnly` and `withinHours`: next-day briefing, for example `withinHours` 24 on a daily schedule.
- `onlyNew` and `monitorId`: monitor mode, returns only new or revised events (`changeType`, `changedFields`, old values).
- `maxItems`: spend cap.

## Pricing example
Pay per event: $0.0015 per calendar event returned. Filtered-out events, unchanged events in monitor mode and failed
runs are free. A full week (about 100 events) costs $0.15; a daily USD high-impact monitor (a few changed events a
day) costs under $0.01 a day. The sample run above cost $0.00008 in platform usage.

## Related
- [Tennis Explorer Scraper](https://apify.com/loamy_barista/tennis-explorer-results-odds)
- [Dataset Merge and Dedupe](https://apify.com/loamy_barista/dataset-merge-dedupe)
- Free weekly sample dataset: https://huggingface.co/datasets/Keel-data/forexfactory-calendar-sample

If this saved you time, a short review on the Store page helps others find it.
