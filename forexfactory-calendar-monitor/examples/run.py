import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/forexfactory-calendar-monitor").call(run_input={
    "currencies": ["USD"],
    "impacts": ["High", "Medium"],
    "maxItems": 40,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["datetimeUtc"], row["currency"], row["impact"], row["title"], row["forecast"], row["previous"])
