import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/website-contact-info-api").call(run_input={
    "websites": ["apify.com", "hubspot.com"],
    "maxPagesPerSite": 5,
})
for site in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(site["domain"], site["primaryEmail"], site["primaryPhone"], site["linkedin"])
