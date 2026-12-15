# Use case: get only the new items from a scheduled scraper

Keel Data built the Actor in this page: https://apify.com/loamy_barista/dataset-merge-dedupe

**The job.** A scraper runs every day and returns the full list each time. You only want the rows you have not seen before
(new listings, new jobs, new leads) so a downstream step does not process repeats.

**The setup.** After each scraper run, call the Actor with `onlyNew` and a stable `monitorId`. The Actor remembers the last
500,000 row keys per `monitorId`; each run returns only rows whose key is new, and the first run returns everything.

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/dataset-merge-dedupe").call(run_input={
    "datasetIds": [os.environ["SCRAPER_DATASET_ID"]],
    "fields": ["url"],
    "onlyNew": True,
    "monitorId": "daily-listings",
})
new_rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(len(new_rows), "new rows")
```

**Price.** $0.0002 per row returned and $0.00005 per run start. Rows already returned earlier are free, so a daily monitor
that finds 200 new rows costs $0.04 a day.

**Proof it runs.** Platform run GkVBRjv7HsmNnhFO5 (2026-12-15) read 498 rows, removed 249 duplicates and returned 249 rows in 0.3 s.

Task page to start from: https://apify.com/loamy_barista/dataset-merge-dedupe/examples/only-new-items-across-daily-scraper-runs

Back to the [guide](deduplicate-and-merge-apify-datasets-guide.md).
