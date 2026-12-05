import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/website-tech-stack-detector").call(run_input={
    "websites": ["apify.com", "allbirds.com", "wordpress.org"],
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["domain"], row["status"], row.get("technologies"))
