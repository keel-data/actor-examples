import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/oddsportal-results-odds-monitor").call(run_input={
    "leagues": ["football/england/premier-league", "football/spain/laliga"],
    "matchStatus": "finished",
    "maxItems": 100,
})
for m in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(m["matchDate"], m["homeTeam"], m["result"], m["awayTeam"], m["favouriteWon"])
