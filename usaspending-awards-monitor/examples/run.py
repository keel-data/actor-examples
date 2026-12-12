import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/usaspending-awards-monitor").call(run_input={
    "keywords": ["cybersecurity"],
    "agencies": ["DOD"],
    "minAmount": 1000000,
    "daysBack": 30,
    "maxItems": 100,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["awardId"], row["recipientName"], row["awardAmount"], row["awardingSubAgency"], row["endDate"])
