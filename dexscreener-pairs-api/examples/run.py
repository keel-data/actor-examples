import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/dexscreener-pairs-api").call(run_input={
    "mode": "newListings",
    "chains": ["solana"],
    "minLiquidityUsd": 10000,
    "maxItems": 15,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["chainId"], row["baseTokenSymbol"], row["priceUsd"], row["liquidityUsd"], row["pairAgeHours"])
