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
