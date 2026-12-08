"""Run on a daily schedule: prints only jobs that are new or changed since the last run with the same monitorId."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/builtin-jobs-api").call(run_input={
    "searchQueries": ["data engineer"],
    "remoteMode": "remote",
    "onlyNew": True,
    "monitorId": "daily-data-engineer",
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["changeType"], job["companyName"], job["title"], job["salaryMin"], job["salaryMax"], job["jobUrl"])
