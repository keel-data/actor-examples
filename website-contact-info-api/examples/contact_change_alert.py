"""Run weekly on a schedule: monitor mode returns only sites whose contacts changed."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/website-contact-info-api").call(run_input={
    "websites": ["apify.com", "hubspot.com"],
    "onlyNew": True,
    "monitorId": "weekly-watch",
})
for site in client.dataset(run["defaultDatasetId"]).iterate_items():
    print("changed:", site["domain"], site["primaryEmail"], site["primaryPhone"])
