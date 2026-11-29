import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/google-news-rss-api").call(run_input={
    "queries": ["artificial intelligence", "electric vehicles"],
    "timeframe": "1d",
    "maxArticlesPerQuery": 10,
})
for a in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(a["query"], a["rank"], a["sourceName"], a["title"])
