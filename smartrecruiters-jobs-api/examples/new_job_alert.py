"""Run on a daily schedule: prints only jobs that are new, changed or removed since the last run with the same monitorId."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/smartrecruiters-jobs-api").call(run_input={
    "companies": ["BoschGroup", "Experian"],
    "keyword": "software engineer",
    "onlyNew": True,
    "monitorId": "daily-software-engineer",
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["changeType"], job["company"], job["title"], job["location"], job["jobUrl"])
