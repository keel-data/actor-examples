# Google News Scraper API: headlines by keyword, topic and country (Apify Actor examples)

Get Google News articles for any keyword, topic or country as flat JSON: headline, publisher, publisher domain, publish
time, Google News link and how many other outlets cover the story. Plain RSS read, no browser and no proxy, so a run is
fast and cheap. Monitor mode (`onlyNew`) returns only articles you have not seen, so a scheduled run is a news alert.

Built by Keel Data. Store page: https://apify.com/loamy_barista/google-news-rss-api

## Sample output
Real output from a platform run on 2026-11-29 (2 queries, past 24 hours, 10 articles each, 20 rows, finished in 4 s).
Full sample: [sample-output.json](sample-output.json).

| Title | Publisher | Published | Query | Rank |
|---|---|---|---|---|
| Tears and defiance: mathematicians grapple to find meaning after flurry of AI solutions | The Guardian | 2026-11-29T18:36:00Z | artificial intelligence | 1 |
| What Is An EREV? Why Automakers Are Putting Gas Engines Back In EVs | Motor1.com | 2026-11-29T16:48:19Z | electric vehicles | 1 |
| Cerebras Systems vs. SoundHound AI: Which Artificial Intelligence Stock Is a Better Buy fo | The Motley Fool | 2026-11-29T19:51:21Z | artificial intelligence | 2 |
| Electricity and gasoline are both expensive. So what’s the cheaper way to fuel a car? | Inquirer.com | 2026-11-29T10:01:00Z | electric vehicles | 2 |
| Instead of Rushing to Buy Nvidia, Here Are 3 Artificial Intelligence (AI) Stocks Down More | Yahoo Finance | 2026-11-29T22:44:55Z | artificial intelligence | 3 |
| I’m Thankful For My Electric Car | InsideEVs | 2026-11-29T09:20:33Z | electric vehicles | 3 |

```json
{
  "title": "Tears and defiance: mathematicians grapple to find meaning after flurry of AI solutions",
  "sourceName": "The Guardian",
  "sourceDomain": "theguardian.com",
  "publishedAt": "2026-11-29T18:36:00Z",
  "relatedCount": 0,
  "rank": 1,
  "query": "artificial intelligence",
  "language": "en-US",
  "country": "US",
  "scrapedAt": "2026-11-29T23:09:53Z",
  "isNew": null,
  "googleNewsUrl": "https://news.google.com/rss/articles/CBMinAFBVV95cUxQZUU5cGE3MUZiN29oW..."
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/google-news-rss-api").call(run_input={
    "queries": ["artificial intelligence"],
    "timeframe": "1d",
    "maxItems": 20,
})
for a in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(a["publishedAt"], a["sourceName"], "-", a["title"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/google-news-rss-api').call({
  queries: ['artificial intelligence'],
  timeframe: '1d',
  maxItems: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach(a => console.log(a.publishedAt, a.sourceName, '-', a.title));
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `news_alert.py` for monitor mode).

## Use cases
- News alerts and brand monitoring: schedule a run with `onlyNew: true` and a `monitorId`; each run returns only new articles.
- AI agents and RAG: current headlines for a topic in one call, with publisher and time on every row.
- Market and competitor research: coverage of companies or products by country and language.
- Media analysis: count coverage by publisher and day; `relatedCount` shows how widely a story is covered.

## Input (main fields)
- `queries`: keywords, one per line; Google News operators work (`"exact phrase"`, `OR`, `-exclude`, `site:`).
- `topics`: TOP, WORLD, NATION, BUSINESS, TECHNOLOGY, ENTERTAINMENT, SPORTS, SCIENCE, HEALTH.
- `language` and `country`: the edition, for example `de` and `DE`.
- `timeframe` (1h, 1d, 7d, 30d, 1y), `maxArticlesPerQuery`, `maxItems`.
- `onlyNew` and `monitorId`: monitor mode.

## Pricing example
Pay per result: $0.0024 per article, no start, proxy or add-on fees. 1,000 articles cost $2.40. The 20-row run above cost
$0.0003 in platform usage. In monitor mode you pay only for new articles; `maxItems` caps spend.

## Use from AI agents
Works through Apify's hosted MCP server (https://mcp.apify.com). Minimal call:
`{"queries": ["<topic>"], "maxItems": 20}`.

## Notes
Reads public Google News RSS feeds: headlines, publisher names and links, no personal data. Links are news.google.com
links that redirect to the publisher; full article text is not fetched.

## Related
- [URL to Markdown API](https://apify.com/loamy_barista/url-to-markdown) for fetching the full text of a linked article
- [YouTube Channel Feed Monitor](https://apify.com/loamy_barista/youtube-channel-feed-monitor)
- [Google Trends API](https://apify.com/loamy_barista/google-trends-api)

If this saved you time, a short review on the Store page helps others find it.
