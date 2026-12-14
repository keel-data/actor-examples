"""Run daily: prints a line only when a watched entity changed status or name."""
import os
from apify_client import ApifyClient

WATCHLIST = ["CO:20268504693"]  # STATE:ID pairs from your vendor list

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/us-business-registry-kyb-monitor").call(run_input={
    "entityIds": WATCHLIST,
    "onlyNew": True,
    "monitorId": "vendor-kyb",
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["monitorStatus"], row["entityKey"], row["entityName"], row["status"],
          "was:", row["previousStatus"], row["changedFields"])
