import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/us-business-registry-kyb-monitor").call(run_input={
    "states": ["CO", "NY", "CT", "OR"],
    "registeredWithinDays": 7,
    "maxResultsPerState": 25,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["state"], row["entityName"], row["status"], row["registrationDate"])
