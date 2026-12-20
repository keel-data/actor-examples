# TED Europa Scraper (Tenders): EU tender alerts and deadlines (Apify Actor examples)

Get EU public tenders from TED Europa (Tenders Electronic Daily, TedEuropa) as flat JSON from the official TED Search
API: filter by keyword, CPV code, country, notice type, value and deadline. Each row has the buyer, procedure type,
publication date, deadline and a deadline countdown (`daysUntilDeadline`, `isDeadlineOpen`), estimated or awarded value,
and links to the notice, documents and submission page. Monitor mode returns only tenders you have not seen before, and
flags later changes to a seen procedure. No key, no proxy, no login. Notice contact persons, emails and phones are not
returned.

Built by Keel Data. Store page: https://apify.com/loamy_barista/ted-europa-tenders-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/ted-europa-tenders-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-20 (run DRp6I2IkDvzgxWsJB, input CPV 72000000 IT services, countries DEU and
AUT, open deadlines only, maxItems 10; usage $0.00009). The 10 rows with the main fields:
[sample-output.json](sample-output.json).

| noticeId | country | title (English) | procedure | published | deadline | days left |
|---|---|---|---|---|---|---|
| 884584-2026 | DEU | Überlassung von Lizenzen Jira (Data Center) und Confluence ( | open | 2026-12-18 | 2027-01-25 | 36 |
| 883992-2026 | DEU | Digitale Straßenzustandserfassung | open | 2026-12-18 | 2027-01-19 | 30 |
| 883936-2026 | DEU | Weiterentwicklung und Betrieb der Website sowie des Cybersic | open | 2026-12-18 | 2027-01-12 | 23 |
| 883881-2026 | DEU | Subscription von Polarion Lizenzen 2027 - 2030 | open | 2026-12-18 | 2027-01-18 | 29 |
| 883714-2026 | DEU | Bereitstellung einer workflowbasierten Plattform für Ambulan | open | 2026-12-18 | 2027-01-19 | 30 |
| 883689-2026 | DEU | Unterstützungsleistungen Fachverfahren LernenBB auf Basis vo | open | 2026-12-18 | 2027-01-27 | 38 |

Source: TED, ted.europa.eu (EU Publications Office, reuse under Commission Decision 2011/833/EU, CC BY 4.0).

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/ted-europa-tenders-monitor").call(run_input={
    "cpvCodes": ["72000000"],
    "countries": ["DEU", "AUT"],
    "onlyOpenDeadlines": True,
    "maxItems": 200,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["noticeId"], row["buyerCountry"], row["deadlineDate"], row["daysUntilDeadline"], row["buyerName"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/ted-europa-tenders-monitor').call({
  cpvCodes: ['72000000'],
  countries: ['DEU', 'AUT'],
  onlyOpenDeadlines: true,
  maxItems: 200,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const t of items) console.log(t.noticeId, t.buyerCountry, t.deadlineDate, t.daysUntilDeadline, t.buyerName);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `daily_tender_alert.py`).

## Daily tender alert
Set `onlyNew` to true and give the search a `monitorId`. The first run returns the current open tenders; every later
run returns only new notices, plus `monitorStatus: "update"` rows (with `previousNoticeId`) when a seen procedure gets a
change or later notice. Already-seen notices are free. See [examples/daily_tender_alert.py](examples/daily_tender_alert.py).

## Pricing example
Pay per result: $0.0008 per tender notice, $0.80 per 1,000, with Apify plan discounts, plus a $0.00005 start fee. Filtered-out
notices, already-seen notices in monitor mode and failed runs are free. The sample run above returned 29 notices (about
$0.02 at list price). A default run of 200 notices cost $0.0012 in platform usage on 2026-12-11.

## Task examples
- [Daily alert: new IT tenders in Germany and Austria](https://apify.com/loamy_barista/ted-europa-tenders-monitor/examples/ted-daily-it-tenders-germany-austria)
- [Open construction tenders over EUR 1M, closing soonest](https://apify.com/loamy_barista/ted-europa-tenders-monitor/examples/ted-open-construction-tenders-over-1m)
- [Cybersecurity tenders across the EU, last 7 days](https://apify.com/loamy_barista/ted-europa-tenders-monitor/examples/ted-cybersecurity-tenders-eu)
- [Contract awards in France this week](https://apify.com/loamy_barista/ted-europa-tenders-monitor/examples/ted-contract-awards-france-this-week)
- [Medical equipment tenders in Italy: new ones only](https://apify.com/loamy_barista/ted-europa-tenders-monitor/examples/ted-medical-equipment-tenders-italy)

## Pairs well with
- [usaspending-awards-monitor](https://apify.com/loamy_barista/usaspending-awards-monitor): US federal contract awards and grants.
- [website-contact-info-api](../website-contact-info-api/): business emails and phones from a company website, once you know the bidder.
- [url-to-markdown](../url-to-markdown/): turn tender documents pages into Markdown for LLM summaries.

If this saved you time, a short review on the Store page helps other buyers find it.
