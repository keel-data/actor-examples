"""Monitor mode: run on a schedule; only videos not returned before come back."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/youtube-channel-feed-monitor").call(run_input={
    "channels": ["https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw"],
    "onlyNew": True,
    "monitorId": "my-watchlist",
})
for v in client.dataset(run["defaultDatasetId"]).iterate_items():
    print("NEW:", v["channelTitle"], v["title"], v["url"])
