# DexScreener Scraper (Dexscreener): new pairs and price alerts (Apify Actor examples)

Get DexScreener (Dex Screener) trading pairs as flat JSON rows from the official DexScreener API: tokens that just
listed a profile or bought a boost, search results for any symbol, or your own watchlist of token and pool addresses.
Each row has price, liquidity, market cap, FDV, volume and price change for 5 minutes to 24 hours, buys and sells and pool age.
Monitor mode returns only pairs you have not seen before, plus price moves above your threshold. No proxy, no login.

Built by Keel Data. Store page: https://apify.com/loamy_barista/dexscreener-pairs-api

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/dexscreener-pairs-api` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-10 (run LHGzl2tuDXAIwRUI4, input `mode` newListings, `chains` solana,
`minLiquidityUsd` 10000, `maxItems` 15; 5 pairs matched; usage $0.0001). Full sample: [sample-output.json](sample-output.json)
(social links removed from the sample).

| chainId | dexId | baseTokenSymbol | quoteTokenSymbol | priceUsd | liquidityUsd | volume24hUsd | pairAgeHours | discoveredVia |
|---|---|---|---|---|---|---|---|---|
| solana | pumpswap | Callouts | SOL | 6.493e-05 | 16,214.01 | 301,871.25 | 0.5 | profiles |
| solana | pumpswap | PIXIE | SOL | 5.46e-05 | 15,689.18 | 168,938.87 | 1 | profiles |
| solana | pumpswap | RTM | SOL | 9.664e-05 | 19,126.09 | 77,913.39 | 0.97 | profiles |
| solana | pumpswap | FUNNY | SOL | 0.0005865 | 49,359.63 | 71,072.63 | 224.48 | boosts |
| solana | pumpswap | Jellykit | SOL | 3.422e-05 | 14,577.51 | 23,287.55 | 207.38 | boosts |

Main fields: `pairKey`, `chainId`, `dexId`, `pairAddress`, `baseToken*` and `quoteToken*` (address, name, symbol),
`priceUsd`, `liquidityUsd`, `fdv`, `marketCap`, `volume5mUsd` to `volume24hUsd`, `priceChange5mPct` to `priceChange24hPct`,
`buys5m` to `sells24h`, `txns24h`, `buySellRatio24h`, `pairCreatedAt`, `pairAgeHours`, `dexScreenerUrl`, `discoveredVia`,
and in monitor mode `changeType` (new or moved) with the previous price and liquidity. Missing values are `null`.

## Python
```python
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
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/dexscreener-pairs-api').call({
  mode: 'newListings',
  chains: ['solana'],
  minLiquidityUsd: 10000,
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items) console.log(p.chainId, p.baseTokenSymbol, p.priceUsd, p.liquidityUsd, p.pairAgeHours);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `new_pair_monitor.py`).

## Modes
- `newListings` (default): tokens that just added a profile or bought a boost, each with its main pair.
- `search`: `searchQueries` such as `PEPE`, up to 30 pairs per query.
- `tokens`: `tokenAddresses` as `chain:address`. `pairs`: `pairAddresses` as `chain:pairAddress`.
- `onlyNew` and `monitorId`: monitor mode. `priceMoveAlertPct`: also return seen pairs that moved by that percent.
- `maxItems`: spend cap.

## Pricing example
Pay per result: $0.002 per pair row, $2 per 1,000, with Apify plan discounts. Filtered-out pairs, unchanged pairs in monitor
mode and failed runs are free. The sample run above returned 5 pairs (about $0.01 at list price). A monitor run every 15
minutes that returns about 3 new pairs costs about $0.006 per run. Data only, not investment advice.

## Task examples
- [Alert: new Solana token pairs on DexScreener](https://apify.com/loamy_barista/dexscreener-pairs-api/examples/dexscreener-new-solana-pairs-alert)
- [Price move alert for my DexScreener token watchlist](https://apify.com/loamy_barista/dexscreener-pairs-api/examples/dexscreener-token-price-move-alert)
- [Find the real market for a token: search sorted by liquidity](https://apify.com/loamy_barista/dexscreener-pairs-api/examples/dexscreener-search-token-by-liquidity)

## Pairs well with
- [stocktwits-trending-symbols](https://apify.com/loamy_barista/stocktwits-trending-symbols): trending ticker alerts for stocks and crypto.
- [forexfactory-calendar-monitor](../forexfactory-calendar-monitor/): economic calendar release alerts.
- [google-trends-api](https://apify.com/loamy_barista/google-trends-api): search interest by keyword.
