"""Build a small CSV lead list of businesses that list a website, for one search."""
import csv
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/google-maps-places-api").call(run_input={
    "queries": ["plumbers in Phoenix, AZ"],
    "maxPlacesPerQuery": 50,
    "includeDetails": True,
    "website": "withWebsite",
    "placeMinimumStars": "4",
})
rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
with open("leads.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "phone", "website", "rating", "fullAddress"])
    for p in rows:
        w.writerow([p["name"], p["phone"], p["website"], p["rating"], p["fullAddress"]])
print(len(rows), "leads written to leads.csv")
