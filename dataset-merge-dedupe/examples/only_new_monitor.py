import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# Run this on a schedule: each run returns only rows not seen by an earlier run with the same monitorId.
run = client.actor("loamy_barista/dataset-merge-dedupe").call(run_input={
    "datasetIds": [os.environ["SOURCE_DATASET_ID"]],
    "fields": ["url"],
    "onlyNew": True,
    "monitorId": "my-pipeline",
})
new_rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(new_rows)} new rows")
