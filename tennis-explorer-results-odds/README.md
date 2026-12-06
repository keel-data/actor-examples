# Tennis Explorer Scraper (TennisExplorer): results, schedule and odds API (Apify Actor examples)

Get tennis match results, the upcoming schedule and pre-match odds from Tennis Explorer (also written TennisExplorer)
as flat JSON rows: ATP, WTA, Challenger and ITF, singles and doubles, any range of days. Each match has the set-by-set
score, the winner, both players' decimal odds, the win probability those odds imply and whether the favourite won.
Monitor mode returns only new or changed matches, so a scheduled run works as a results and odds-movement alert.

Built by Keel Data. Store page: https://apify.com/loamy_barista/tennis-explorer-results-odds

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/tennis-explorer-results-odds` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-06 (run wNzm1y98gxjRY5tDx, input `daysBack` 1, `type` atp-single,
`maxItems` 40, usage $0.00058). Full sample: [sample-output.json](sample-output.json).

| matchDate | tournament | player1 | player2 | score | winner | odds 1 / 2 | impliedProbPlayer1 | favouriteWon |
|---|---|---|---|---|---|---|---|---|
| 2026-12-06 | Bogota challenger | Aboian V. | Kozlov S. | 7-6(3) 6-3 | player1 | 2.59 / 1.47 | 0.362 | false |
| 2026-12-06 | Temuco challenger | Gomez F. | Kicker N. | 7-5 7-5 | player1 | 1.47 / 2.55 | 0.634 | true |
| 2026-12-06 | Soma Bay 2 challenger | Gulin S. | Misolic F. | 7-5 6-4 | player1 | 2.54 / 1.47 | 0.367 | false |
| 2026-12-06 | Chisinau 2 challenger | Faurel T. | Talan Lopatic L. | 6-2 7-6(7) | player1 | 1.24 / 3.81 | 0.754 | true |

Fields on every row: `matchId`, `matchDate`, `startTimeLocal`, `startTimeUtc`, `status` (finished, retired,
walkover, in_progress, scheduled), `tour`, `matchType`, `tournament`, `player1`, `player2`, `score`, `set1` to `set5`,
`winner`, `oddsPlayer1`, `oddsPlayer2`, `impliedProbPlayer1`, `impliedProbPlayer2`, `favourite`, `favouriteWon`,
`changeType` (monitor mode), `scrapedAt`. Missing values are `null`.

## Python
```python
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
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/tennis-explorer-results-odds').call({
  daysBack: 1,
  type: 'atp-single',
  maxItems: 40,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const m of items) console.log(m.matchDate, m.tournament, m.player1, m.player2, m.score, m.oddsPlayer1, m.oddsPlayer2);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `odds_movement_monitor.py`).

## Input (main fields)
- `dates`: match days as YYYY-MM-DD. Empty uses `daysBack` and `daysAhead`.
- `type`: all, atp-single, wta-single, atp-double, wta-double. `status`: all, finished, scheduled.
- `tournaments` and `players`: keep only matches whose tournament or player name contains one of these words.
- `onlyNew` and `monitorId`: monitor mode, returns only new or changed matches.
- `maxItems`: spend cap.

## Pricing example
Pay per event: $0.005 per match returned. Failed day pages, filtered-out matches and unchanged matches in monitor mode
are free. 1,000 matches cost $5.00; one day of all results (about 300 matches) costs $1.50; a daily monitor of one
tournament (about 20 matches) costs $0.10. The sample run above cost $0.00058 in platform usage.

## Related
- [ForexFactory Economic Calendar Monitor](https://apify.com/loamy_barista/forexfactory-calendar-monitor)
- [Dataset Merge and Dedupe](https://apify.com/loamy_barista/dataset-merge-dedupe)

If this saved you time, a short review on the Store page helps others find it.
