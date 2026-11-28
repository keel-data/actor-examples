import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/google-maps-places-api").call(run_input={
    "queries": ["dentists in Denver, CO"],
    "maxPlacesPerQuery": 10,
    "includeDetails": True,
})
for place in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(place["rank"], place["name"], "|", place["category"], "|", place["rating"], "|", place["phone"])
