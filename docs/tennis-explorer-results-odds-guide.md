---
title: Tennis Explorer (TennisExplorer) results and odds API: guide
---
# Tennis Explorer (TennisExplorer) results and odds API: guide

This guide shows how to pull tennis match results, the schedule and pre-match odds from Tennis Explorer as flat JSON, and
how to turn it into an odds-movement alert. Keel Data built the Actor; the Store page is
[https://apify.com/loamy_barista/tennis-explorer-results-odds](https://apify.com/loamy_barista/tennis-explorer-results-odds).

## What you get
One row per match: ATP, WTA, Challenger and ITF, singles and doubles. Fields include `matchDate`, `tournament`, `player1`,
`player2`, `score`, `set1` to `set5`, `winner`, `oddsPlayer1`, `oddsPlayer2`, the win probability the odds imply
(`impliedProbPlayer1`), the `favourite` and `favouriteWon`. Missing values are `null`.

## Run it
Open the Store page, set `daysBack` to 1, `type` to `atp-single` and `maxItems` to 40, and press Start. Or call it from code:

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/tennis-explorer-results-odds").call(run_input={"daysBack": 1, "type": "atp-single", "maxItems": 40})
for m in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(m["matchDate"], m["tournament"], m["player1"], m["player2"], m["score"])
```

AI agents can use it as a tool through the Apify MCP server: `https://mcp.apify.com/?tools=loamy_barista/tennis-explorer-results-odds`.

## Real sample rows
From a platform run on 2026-12-06 (run wNzm1y98gxjRY5tDx, 40 matches, platform usage $0.00058):

| matchDate | tournament | player1 | player2 | score | odds 1 / 2 | favouriteWon |
|---|---|---|---|---|---|---|
| 2026-12-06 | Bogotá challenger | Aboian V. | Kozlov S. | 7-6(3) 6-3 | 2.59 / 1.47 | False |
| 2026-12-06 | Temuco challenger | Gomez F. | Kicker N. | 7-5 7-5 | 1.47 / 2.55 | True |
| 2026-12-06 | Soma Bay 2 challenger | Gulin S. | Misolic F. | 7-5 6-4 | 2.54 / 1.47 | False |
| 2026-12-06 | Chisinau 2 challenger | Faurel T. | Talan Lopatic L. | 6-2 7-6(7) | 1.24 / 3.81 | True |
| 2026-12-06 | Hersonissos 7 challenger | Rottgering M. | Peniston R. | 6-2 2-6 7-6(3) | 1.43 / 2.68 | True |
| 2026-12-06 | Trnava challenger | Maxted L. | Young G. | 7-5 6-4 | 1.76 / 1.97 | True |

## Price
$0.005 per match returned ($5 per 1,000). Failed pages, filtered-out matches and unchanged matches in monitor mode are free.
One day of results (about 300 matches) costs about $1.50. A monitor on one tournament (about 20 matches) costs about $0.10.

## Next steps
- Code: [examples folder](https://github.com/keel-data/actor-examples/tree/main/tennis-explorer-results-odds).
- Run it now: [https://apify.com/loamy_barista/tennis-explorer-results-odds](https://apify.com/loamy_barista/tennis-explorer-results-odds)
