"""Weekly: list URLs of a site that the Wayback Machine archived for the first time since the last run."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/wayback-snapshot-monitor").call(run_input={
    "urls": ["example.com"],
    "matchType": "host",
    "outputMode": "pages",
    "onlyNew": True,
    "monitorId": "example-new-pages",
    "maxItems": 200,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print("NEW PAGE", row["url"])
