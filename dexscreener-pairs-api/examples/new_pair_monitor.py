"""Run every 10-15 minutes (cron or an Apify schedule). With onlyNew, each pair is returned and charged once."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/dexscreener-pairs-api").call(run_input={
    "mode": "newListings",
    "chains": ["solana"],
    "minLiquidityUsd": 10000,
    "onlyNew": True,
    "monitorId": "new-solana-pairs",
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print("NEW PAIR", row["baseTokenSymbol"], row["liquidityUsd"], row["dexScreenerUrl"])
