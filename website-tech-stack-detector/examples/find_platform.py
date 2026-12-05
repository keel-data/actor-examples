"""Filter a lead list down to the sites that run a given technology."""
import os
import sys
from apify_client import ApifyClient

wanted = sys.argv[1] if len(sys.argv) > 1 else "Shopify"
sites = sys.argv[2:] or ["allbirds.com", "wordpress.org", "apify.com"]
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/website-tech-stack-detector").call(run_input={"websites": sites})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    if row["status"] == "ok" and wanted.lower() in (row.get("technologies") or "").lower():
        print(row["domain"], "->", row["technologies"])
