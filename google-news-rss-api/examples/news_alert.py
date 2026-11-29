"""Run this on a schedule (for example hourly). Monitor mode returns only articles not seen by earlier runs
with the same monitorId, so every row printed is new."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/google-news-rss-api").call(run_input={
    "queries": ['"your company name"', "your product -jobs"],
    "timeframe": "1d",
    "onlyNew": True,
    "monitorId": "brand-alert",
})
new = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(len(new), "new articles")
for a in new:
    print("-", a["sourceName"], a["title"], a["googleNewsUrl"])
