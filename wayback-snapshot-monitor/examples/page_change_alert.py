"""Run once a day (cron or an Apify schedule). Only captures archived since the last run are returned and billed."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/wayback-snapshot-monitor").call(run_input={
    "urls": ["https://apify.com/pricing"],
    "outputMode": "snapshots",
    "onlyChanges": True,
    "onlyNew": True,
    "monitorId": "pricing-page-watch",
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print("CHANGED", row["url"], row["capturedAt"], row["snapshotUrl"])
