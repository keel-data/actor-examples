"""Run once a day (cron or an Apify schedule). Only awards not seen before are returned and billed."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/usaspending-awards-monitor").call(run_input={
    "keywords": ["cybersecurity"],
    "agencies": ["DOD"],
    "minAmount": 1000000,
    "daysBack": 30,
    "onlyNew": True,
    "monitorId": "dod-cyber",
})
for a in client.dataset(run["defaultDatasetId"]).iterate_items():
    flag = "CHANGED" if a.get("monitorStatus") == "update" else "NEW"
    print(flag, a["awardId"], a["recipientName"], a["awardAmount"], a["awardUrl"])
