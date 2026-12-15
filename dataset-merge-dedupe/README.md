# Merge and Dedupe Datasets: Remove Duplicates, Only New Items (Apify Actor examples)

Merge several Apify datasets, CSV or JSON files and Google Sheets into one clean list, and remove duplicate rows by the
fields you choose (or by the whole row). Get the unique rows, only the duplicates, or just the counts. Turn on `onlyNew`
with a `monitorId` and a scheduled run returns only rows that no earlier run returned. Your rows come back unchanged, in
source order, first copy kept. Runs with limited permissions: it reads only the datasets you pick. No key, no proxy, no login.

Built by Keel Data. Store page: https://apify.com/loamy_barista/dataset-merge-dedupe

**Cost: $0.0002 per output row** (10,000 unique rows = $2.00) plus $0.00005 per run start. Removed duplicates, rows an
earlier monitor run already returned, and failed runs are not charged.

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/dataset-merge-dedupe` as a remote MCP server URL in any MCP client.

## Switching from lukaskrivka/dedup-datasets
The same input works: `datasetIds`, `fields`, `output`, `datasetIdsOfFilterItems`, `fieldsToLoad`, `nullAsUnique`,
`appendDatasetIds`, `offset`, `limit` and `outputDatasetId`. Options that only tuned the old engine (`mode`, `outputTo`,
`parallelLoads`, `parallelPushes`, `uploadBatchSize`) are accepted and ignored. JavaScript transform functions are not run.

## Sample output
Real output from a platform run on 2026-12-15 (run GkVBRjv7HsmNnhFO5, status SUCCEEDED, platform usage $0.0002). Input: the
public country-list CSV (249 rows, public domain data) passed twice, deduped on `Code` with `ignoreCase`, `appendDatasetIds` on.
Result: 498 rows read, 249 unique, 249 duplicates removed, 249 rows returned in 0.3 s.
First 10 rows with all fields: [sample-output.json](sample-output.json). First 8 rows:

| Code | Name |
|---|---|
| AF | Afghanistan |
| AL | Albania |
| DZ | Algeria |
| AS | American Samoa |
| AD | Andorra |
| AO | Angola |
| AI | Anguilla |
| AQ | Antarctica |

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/dataset-merge-dedupe").call(run_input={
    "dataUrls": ["https://raw.githubusercontent.com/datasets/country-list/master/data.csv"] * 2,
    "fields": ["Code"],
    "ignoreCase": True,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["Code"], row["Name"])
```
More: [examples/run.py](examples/run.py), [examples/only_new_monitor.py](examples/only_new_monitor.py).

## JavaScript
```javascript
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("loamy_barista/dataset-merge-dedupe").call({
  dataUrls: ["https://raw.githubusercontent.com/datasets/country-list/master/data.csv"],
  fields: ["Code"],
  ignoreCase: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length);
```
More: [examples/run.js](examples/run.js).

## Pricing example
Pay per event: $0.0002 per output row, $0.00005 per run start. Bronze, Silver and Gold plans get 10%, 20% and 30% off the row price.
A 10,000-row unique list = $2.00. A daily monitor that finds 200 new rows = $0.04 a day. The run above cost $0.0002 in platform usage.

## Task pages (open one, change the input, run)
- [Daily monitor: only new rows from a CSV feed](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/daily-only-new-rows-from-a-csv-feed)
- [Remove duplicate rows from a CSV by one column](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-csv-by-one-column)
- [Dedupe a company list by domain, ignoring case](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-company-list-by-domain)
- [Remove duplicates from an Apify dataset by key](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-apify-dataset-by-key-field)
- [Merge datasets: combine CSV files and dedupe](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/merge-two-csv-files-and-dedupe)
- [Deduplicate a dataset: list only the duplicate rows](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/show-only-the-duplicate-rows)
- [Only new items across daily scraper runs](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/only-new-items-across-daily-scraper-runs)

## Pairs well with
- [us-business-registry-kyb-monitor](../us-business-registry-kyb-monitor): feed its changed-entity rows into a deduped vendor list.
- [ted-europa-tenders-monitor](../ted-europa-tenders-monitor): merge tender runs across keywords, keep one row per notice.
- [usaspending-awards-monitor](../usaspending-awards-monitor): merge award pulls across date ranges without repeats.

Example code in this folder is MIT licensed.
