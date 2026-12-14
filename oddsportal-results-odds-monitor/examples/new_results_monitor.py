"""Run daily: prints only matches that are new or changed since the last run."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/oddsportal-results-odds-monitor").call(run_input={
    "leagues": ["football/england/premier-league"],
    "matchStatus": "finished",
    "onlyNew": True,
    "monitorId": "epl-results",
})
for m in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(m["changeType"], m["homeTeam"], m["result"], m["awayTeam"], m["changedFields"])
