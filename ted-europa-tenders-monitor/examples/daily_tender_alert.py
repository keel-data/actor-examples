"""Run once a day (cron or an Apify schedule). Only tenders not seen before are returned and billed."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/ted-europa-tenders-monitor").call(run_input={
    "cpvCodes": ["72000000"],
    "countries": ["DEU", "AUT"],
    "onlyOpenDeadlines": True,
    "onlyNew": True,
    "monitorId": "it-tenders-de-at",
})
for t in client.dataset(run["defaultDatasetId"]).iterate_items():
    flag = "UPDATE" if t.get("monitorStatus") == "update" else "NEW"
    print(flag, t["noticeId"], t["deadlineDate"], t["buyerName"], t["noticeUrl"])
