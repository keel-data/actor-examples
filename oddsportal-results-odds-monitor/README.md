# OddsPortal Scraper (Odds Portal): results, closing odds (Apify Actor examples)

Get finished-match results from OddsPortal (Odds Portal) for any league as flat JSON: score, winner, average and best
closing odds for home, draw and away, margin-free implied probabilities, bookmaker margin, whether the favourite won, and the
average price the winning outcome paid. One flat row per match for every sport. Monitor mode (`onlyNew`) returns only matches
that are new or changed since your last run, with `changedFields` and previous values. Public league results pages only: no
login, no key, no proxy.

Built by Keel Data. Store page: https://apify.com/loamy_barista/oddsportal-results-odds-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/oddsportal-results-odds-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-14 (run PQzgRZIMhZNIVx6TL, default input: Premier League, LaLiga and NBA finished
matches, 100 rows returned, platform usage $0.0001). Rows per league: LaLiga 50, Premier League 50.
First 10 rows with all fields: [sample-output.json](sample-output.json). First 8 rows (odds are home / draw / away averages):

| Date | League | Match | Result | Avg odds | Margin % | Favourite won |
|---|---|---|---|---|---|---|
| 2026-12-14 | Premier League | Hull - Tottenham | 2:0 | 4.69 / 3.59 / 1.79 | 5.04 | False |
| 2026-12-13 | Premier League | Crystal Palace - Manchester Utd | 2:1 | 3.07 / 3.66 / 2.21 | 5.14 | False |
| 2026-12-13 | Premier League | Coventry - Aston Villa | 0:6 | 3.79 / 3.6 / 1.94 | 5.71 | True |
| 2026-12-13 | Premier League | Arsenal - Bournemouth | 4:1 | 1.57 / 4.24 / 5.65 | 4.98 | True |
| 2026-12-13 | Premier League | Brighton - Everton | 2:1 | 1.73 / 3.8 / 4.78 | 5.04 | True |
| 2026-12-13 | Premier League | Sunderland - Nottingham | 2:2 | 3.88 / 3.17 / 2.1 | 4.94 | False |
| 2026-12-12 | Premier League | Manchester City - Chelsea | 3:3 | 1.65 / 4.3 / 4.73 | 5 | False |
| 2026-12-12 | Premier League | Fulham - Brentford | 0:2 | 3.01 / 3.41 / 2.33 | 5.47 | True |

Source: oddsportal.com public league results pages.

## Python
```python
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
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/oddsportal-results-odds-monitor').call({
  leagues: ['football/england/premier-league', 'football/spain/laliga'],
  matchStatus: 'finished',
  maxItems: 100,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const m of items) console.log(m.matchDate, m.homeTeam, m.result, m.awayTeam, m.favouriteWon);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `new_results_monitor.py`).

## New results monitor
Set `onlyNew` to true and a `monitorId`. The first run returns the current results; every later run returns only matches that
are new or whose score, status or odds changed, with `changeType`, `changedFields` and the previous values. See
[examples/new_results_monitor.py](examples/new_results_monitor.py).

## Pricing example
Pay per result: $0.0018 per match row, $1.80 per 1,000, with Apify plan discounts. Unchanged matches in monitor mode and
failed runs are free. The default run (3 leagues, about 100 finished matches) costs about $0.18 at list price. The sample run
above used $0.0001 in platform usage.

## Pairs well with
[tennis-explorer-results-odds](../tennis-explorer-results-odds/) for tennis results and odds, [forexfactory-calendar-monitor](../forexfactory-calendar-monitor/) for the macro calendar, and [dexscreener-pairs-api](../dexscreener-pairs-api/) for on-chain pairs.

Keel Data built this Actor. If it saves you time, a review on the Store page helps others find it.
