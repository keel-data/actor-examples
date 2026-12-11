import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/ted-europa-tenders-monitor").call(run_input={
    "cpvCodes": ["72000000"],
    "countries": ["DEU", "AUT"],
    "onlyOpenDeadlines": True,
    "maxItems": 200,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["noticeId"], row["buyerCountry"], row["deadlineDate"], row["daysUntilDeadline"], row["buyerName"])
