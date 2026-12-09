import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/smartrecruiters-jobs-api").call(run_input={
    "companies": ["BoschGroup", "Experian"],
    "keyword": "software engineer",
    "maxItems": 15,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["company"], job["title"], job["location"], job["jobUrl"])
