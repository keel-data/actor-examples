import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/tennis-explorer-results-odds").call(run_input={
    "daysBack": 1,
    "type": "atp-single",
    "maxItems": 40,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["matchDate"], row["tournament"], row["player1"], row["player2"], row["score"], row["oddsPlayer1"], row["oddsPlayer2"])
