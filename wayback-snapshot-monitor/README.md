# Wayback Machine Scraper (Changes): Archive.org page change alerts (Apify Actor examples)

Get the Wayback Machine (Archive.org, Internet Archive, web.archive.org) capture history of any URL or site as flat JSON,
through the Archive's public CDX index. Each row has the capture time, HTTP status, MIME type, content hash, archived size,
a snapshot link, and change flags against the previous capture (content changed, status changed, days since previous).
Use `pages` mode to list every archived URL on a site, and monitor mode (`onlyNew`) to get only captures or pages that
appeared since your last run. Capture metadata only, no page bodies. No key, no proxy, no login.

Built by Keel Data. Store page: https://apify.com/loamy_barista/wayback-snapshot-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/wayback-snapshot-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-13 (run PmMIrXYZet9xkVPe9, input: `https://apify.com/pricing` and
`https://example.com/`, 20 newest captures each, 38 rows returned, platform usage $0.0001). First 10 rows with all fields:
[sample-output.json](sample-output.json). Capture history of one public pricing page, newest first:

| capturedAt (UTC) | statusCode | changeType | archivedBytes | daysSincePreviousCapture |
|---|---|---|---|---|
| 2026-12-13 20:20 | 200 | content_changed | 70997 | 1.39 |
| 2026-12-12 11:03 | 200 | content_changed | 70967 | 2.5 |
| 2026-12-09 22:59 | 200 | content_changed | 71037 | 2.35 |
| 2026-12-07 14:29 | 200 | content_changed | 70933 | 0.18 |
| 2026-12-07 10:13 | 200 | content_changed | 70975 | 3.38 |
| 2026-12-04 01:07 | 200 | content_changed | 73963 | 0.22 |
| 2026-12-03 19:49 | 200 | content_changed | 73952 | 0.21 |
| 2026-12-03 14:42 | 200 | content_changed | 73436 | 1.31 |

Source: Internet Archive Wayback Machine CDX server (public index).

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/wayback-snapshot-monitor").call(run_input={
    "urls": ["https://apify.com/pricing"],
    "outputMode": "snapshots",
    "onlyChanges": True,
    "maxSnapshotsPerUrl": 20,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["capturedAt"], row["statusCode"], row["changeType"], row["snapshotUrl"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/wayback-snapshot-monitor').call({
  urls: ['https://apify.com/pricing'],
  outputMode: 'snapshots',
  onlyChanges: true,
  maxSnapshotsPerUrl: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const s of items) console.log(s.capturedAt, s.statusCode, s.changeType, s.snapshotUrl);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `page_change_alert.py`, `new_pages_on_site.py`).

## Page change alert
Set `onlyNew` to true and give the watch a `monitorId`. The first run returns the current history for your URLs; every later
run returns only captures archived since the last run. With `onlyChanges` on, unchanged captures are skipped, so a daily run
on a competitor pricing page returns a row only when the archived content differs. See [examples/page_change_alert.py](examples/page_change_alert.py).

## New pages on a site
Use `outputMode: "pages"` with `matchType: "host"` and `onlyNew: true` to get URLs the Archive saw for the first time since
your last run. See [examples/new_pages_on_site.py](examples/new_pages_on_site.py).

## Pricing example
Pay per result: $0.0021 per snapshot row, $2.10 per 1,000, with Apify plan discounts. Unchanged captures, already-seen
rows in monitor mode and failed runs are free. The default run (2 URLs, about 38 rows) costs about $0.08 at list price.
The sample run above used $0.0001 in platform usage.

## Task examples
- [Daily alert: competitor pricing page changes](https://apify.com/loamy_barista/wayback-snapshot-monitor/examples/competitor-pricing-page-change-alerts)
- [Find new pages on a website (weekly)](https://apify.com/loamy_barista/wayback-snapshot-monitor/examples/new-pages-on-a-website-discovery)
- [Page snapshot on a date (compliance evidence)](https://apify.com/loamy_barista/wayback-snapshot-monitor/examples/what-did-this-page-look-like-on-a-date)

## Pairs well with
[url-to-markdown](../url-to-markdown/) to turn a snapshot link into clean Markdown, and [website-tech-stack-detector](../website-tech-stack-detector/) to see what a site runs today.

Keel Data built this Actor. If it saves you time, a review on the Store page helps others find it.
