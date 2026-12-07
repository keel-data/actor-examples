"""Daily alert: high-impact events in the next 24 hours, only new or revised ones after the first run.
Schedule this Actor input on Apify and read the dataset, or call it from cron as below."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/forexfactory-calendar-monitor").call(run_input={
    "impacts": ["High"],
    "withinHours": 24,
    "onlyNew": True,
    "monitorId": "high-impact-daily",
})
for e in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(e["changeType"], e["datetimeUtc"], e["currency"], e["title"], e["forecast"], e["previous"], e["changedFields"])
