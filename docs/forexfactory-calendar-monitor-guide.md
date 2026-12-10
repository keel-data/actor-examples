---
title: ForexFactory (Forex Factory) economic calendar API: guide
---
# ForexFactory (Forex Factory) economic calendar API: guide

This guide shows how to get the ForexFactory economic calendar as flat JSON and how to run it as a data-release alert.
Keel Data built the Actor; the Store page is [https://apify.com/loamy_barista/forexfactory-calendar-monitor](https://apify.com/loamy_barista/forexfactory-calendar-monitor). The Actor reads the weekly calendar export that
ForexFactory publishes itself (one request per run), not the website pages.

## What you get
One row per calendar event: `title`, `currency`, `impact` (High, Medium, Low, Holiday), `dateUtc`, `timeUtc`,
`datetimeNewYork`, `forecast`, `previous`, numeric `forecastValue` and `previousValue`, and `forecastMinusPrevious`.
Monitor mode adds `changeType` and `changedFields` so a scheduled run returns only new or revised events.

## Run it
Set `currencies` to USD, impact to High and Medium, `maxItems` to 40 and press Start, or:

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/forexfactory-calendar-monitor").call(run_input={"currencies": ["USD"], "impacts": ["High", "Medium"], "maxItems": 40})
for e in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(e["dateUtc"], e["timeUtc"], e["currency"], e["impact"], e["title"], e["forecast"], e["previous"])
```

AI agents can use it as a tool through the Apify MCP server: `https://mcp.apify.com/?tools=loamy_barista/forexfactory-calendar-monitor`.

## Real sample rows
From a platform run on 2026-12-07 (run GuRoohoaSYISamzi8, USD High and Medium impact, platform usage $0.00008):

| UTC time | currency | impact | event | forecast | previous |
|---|---|---|---|---|---|
| 2026-12-09 19:00 | USD | High | FOMC Economic Projections | None | None |
| 2026-12-09 19:00 | USD | High | FOMC Statement | None | None |
| 2026-12-09 19:00 | USD | High | Federal Funds Rate | 4.25% | 4.00% |
| 2026-12-09 19:30 | USD | High | FOMC Press Conference | None | None |
| 2026-12-10 13:30 | USD | High | CPI m/m | -0.1% | 0.4% |
| 2026-12-10 13:30 | USD | High | CPI y/y | 3.7% | 3.7% |
| 2026-12-10 13:30 | USD | High | Core CPI m/m | 0.2% | 0.3% |
| 2026-12-10 13:30 | USD | High | Core CPI y/y | 2.9% | 2.6% |
| 2026-12-11 19:00 | USD | Medium | FOMC Member Waller Speaks | None | None |

## Price
$0.0015 per calendar event returned. A full week (about 100 events) costs about $0.15. A daily USD high-impact monitor costs
under $0.01 a day. Failed runs and unchanged events in monitor mode are free.

## Next steps
- Code: [examples folder](https://github.com/keel-data/actor-examples/tree/main/forexfactory-calendar-monitor).
- Run it now: [https://apify.com/loamy_barista/forexfactory-calendar-monitor](https://apify.com/loamy_barista/forexfactory-calendar-monitor)
