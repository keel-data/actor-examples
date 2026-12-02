"""Remote data engineer jobs from company career sites. Set APIFY_TOKEN first."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/career-site-jobs-api").call(run_input={
    "keywords": ["data engineer"],
    "remoteOnly": True,
    "maxItems": 15,
    "descriptionMaxLength": 0,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["company"], "|", job["title"], "|", job["location"], "|", job["applyUrl"])
