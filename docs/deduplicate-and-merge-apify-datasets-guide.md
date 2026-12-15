# Deduplicate and merge Apify datasets (when dedup-datasets runs fail)

Keel Data built the Actor in this guide: https://apify.com/loamy_barista/dataset-merge-dedupe

## What it does
It merges Apify datasets, public CSV or JSON files and shared Google Sheets into one list and removes duplicate rows by the
fields you choose, or by the whole row. You get the unique rows, only the duplicates, or only the counts. Rows come back
unchanged, in source order, with the first copy kept.

Cost: $0.0002 per output row (10,000 unique rows = $2.00) plus $0.00005 per run start. Removed duplicates, rows an earlier
monitor run already returned, and failed runs are not charged.

## Run it
Python:
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/dataset-merge-dedupe").call(run_input={
    "datasetIds": ["<dataset id A>", "<dataset id B>"],
    "fields": ["url"],
})
rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
```

JavaScript:
```javascript
import { ApifyClient } from "apify-client";
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("loamy_barista/dataset-merge-dedupe").call({
  datasetIds: ["<dataset id A>", "<dataset id B>"],
  fields: ["url"],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
```

## Switching from lukaskrivka/dedup-datasets
The same input names work: `datasetIds`, `fields`, `output`, `datasetIdsOfFilterItems`, `fieldsToLoad`, `nullAsUnique`,
`appendDatasetIds`, `offset`, `limit`, `outputDatasetId`. Engine-tuning options (`mode`, `outputTo`, `parallelLoads`,
`parallelPushes`, `uploadBatchSize`) are accepted and ignored. JavaScript transform functions are not run: a run that passes one
stops with a clear message and charges nothing.

## Real sample output
Platform run GkVBRjv7HsmNnhFO5 (2026-12-15, SUCCEEDED, $0.0002): the public country-list CSV passed twice and deduped on
`Code` with `ignoreCase`. 498 rows read, 249 unique, 249 duplicates removed, 249 rows returned in 0.3 s.

```json
{"Name": "Afghanistan", "Code": "AF", "__datasetId__": "https://raw.githubusercontent.com/datasets/country-list/master/data.csv"}
```
More rows: [sample-output.json](https://github.com/keel-data/actor-examples/blob/main/dataset-merge-dedupe/sample-output.json)

## Ready-made task pages
- [Daily monitor: only new rows from a CSV feed](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/daily-only-new-rows-from-a-csv-feed)
- [Remove duplicate rows from a CSV by one column](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-csv-by-one-column)
- [Remove duplicates from an Apify dataset by key](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-apify-dataset-by-key-field)
- [Merge datasets: combine CSV files and dedupe](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/merge-two-csv-files-and-dedupe)

Use-case page: [Only new items from a scheduled scraper](dataset-merge-dedupe-only-new-items.md)
