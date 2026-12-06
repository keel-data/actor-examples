"""Schedule this hourly: each run prints only matches that are new or whose odds, start time or status changed."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/tennis-explorer-results-odds").call(run_input={
    "daysBack": 0,
    "daysAhead": 1,
    "status": "scheduled",
    "onlyNew": True,
    "monitorId": "daily-schedule-watch",
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["changeType"], row["startTimeUtc"], row["player1"], "vs", row["player2"], row["oddsPlayer1"], row["oddsPlayer2"])
