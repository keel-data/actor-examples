import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# Merge two copies of a public CSV and keep one row per country code.
run = client.actor("loamy_barista/dataset-merge-dedupe").call(run_input={
    "dataUrls": [
        "https://raw.githubusercontent.com/datasets/country-list/master/data.csv",
        "https://raw.githubusercontent.com/datasets/country-list/master/data.csv",
    ],
    "fields": ["Code"],
    "ignoreCase": True,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["Code"], row["Name"])
