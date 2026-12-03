import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/youtube-channel-feed-monitor").call(run_input={
    "channels": ["https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw"],
    "maxVideosPerChannel": 5,
})
for v in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(v["publishedAt"], v["channelTitle"], v["title"], v["url"])
