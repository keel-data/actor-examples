import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# CVEs CISA added to its Known Exploited Vulnerabilities catalog in the last 30 days.
run = client.actor("loamy_barista/vuln-feed-monitor").call(run_input={
    "mode": "kev",
    "lookbackDays": 30,
    "maxItems": 20,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["cveId"], row["severity"], row["kevDueDate"], row["vendors"])
