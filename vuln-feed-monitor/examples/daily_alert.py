import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
# Run this once a day. onlyNew keeps state under monitorId, so each run returns only unseen CVEs
# (changeType "new") and older CVEs CISA has just added to KEV (changeType "added-to-kev").
run = client.actor("loamy_barista/vuln-feed-monitor").call(run_input={
    "keywords": ["fortinet", "citrix", "wordpress"],
    "lookbackDays": 2,
    "onlyNew": True,
    "monitorId": "my-stack",
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["changeType"], row["cveId"], row["severity"], row["cvssScore"], row["epssScore"], row["vendors"])
