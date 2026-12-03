# YouTube Channel Videos Monitor: new uploads as JSON (Apify Actor examples)

Get the latest videos from YouTube channels, handles or playlists as flat JSON: title, URL, publish date, views, likes,
description, thumbnail and a Shorts flag. Monitor mode returns only uploads you have not seen, so a scheduled run is a
new-upload alert. Reads public channel feeds: no login, no API key, no proxy.

Built by Keel Data. Store page: https://apify.com/loamy_barista/youtube-channel-feed-monitor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/youtube-channel-feed-monitor` as a remote MCP server URL in any MCP client; the Actor then appears as one tool.

**Start with a ready-made example:**
- [Daily alert: new uploads from competitor YouTube channels](https://apify.com/loamy_barista/youtube-channel-feed-monitor/examples/new-upload-alert-for-competitor-youtube-channels)
- [Latest long-form videos from YouTube channels, Shorts excluded](https://apify.com/loamy_barista/youtube-channel-feed-monitor/examples/latest-videos-from-youtube-channels-without-shorts)
- [Find YouTube channel videos that mention your keywords](https://apify.com/loamy_barista/youtube-channel-feed-monitor/examples/youtube-videos-matching-keywords-from-channels)

## Sample output
Real output from a platform run on 2026-12-03 (2 channels, 5 newest videos each, descriptions cut to 200 characters).
Full sample: [sample-output.json](sample-output.json).

| Channel | Title | Published | Views |
|---|---|---|---|
| Google for Developers | How doctors and developers are using MedGemma | 2026-12-03 | 309 |
| Fireship | Did AI just crack the 49 year old math that secures the internet? | 2026-12-02 | 1363216 |
| Google for Developers | Introducing MedGemma 2 | 2026-12-03 | 19057 |
| Fireship | The biggest launch in gaming history has one major flaw... | 2026-11-30 | 1608288 |
| Google for Developers | 5 developer tips for working with Gemini 4 | 2026-11-25 | 40525 |
| Fireship | The wild world of tech in 2027... | 2026-11-27 | 2513323 |

```json
{
  "videoId": "GaPpzKrdoLk",
  "title": "How doctors and developers are using MedGemma",
  "url": "https://www.youtube.com/watch?v=GaPpzKrdoLk",
  "isShort": false,
  "publishedAt": "2026-12-03T20:00:32Z",
  "updatedAt": "2026-12-03T20:00:33Z",
  "description": "Healthcare workers in hospitals and remote clinics around the world face high patient volumes and limited access to specialized support. MedGemma is a collection of open models designed to understand ",
  "thumbnailUrl": "https://i4.ytimg.com/vi/GaPpzKrdoLk/hqdefault.jpg",
  "views": 309,
  "ratingCount": 47,
  "ratingAverage": 5,
  "channelId": "UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "channelTitle": "Google for Developers",
  "channelUrl": "https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "playlistId": null,
  "sourceInput": "https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "feedUrl": "https://www.youtube.com/feeds/videos.xml?channel_id=UC_x5XG1OV2P6uZZ5FSM9Ttw",
  "scrapedAt": "2026-12-03T23:09:41Z",
  "isNew": null
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/youtube-channel-feed-monitor").call(run_input={
    "channels": ["@GoogleDevelopers", "https://www.youtube.com/channel/UCsBjURrPoezykLs9EqgamOA"],
    "maxVideosPerChannel": 5,
    "excludeShorts": True,
})
for v in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(v["publishedAt"], v["channelTitle"], "-", v["title"], v["url"])
```

## JavaScript
```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/youtube-channel-feed-monitor').call({
  channels: ['@GoogleDevelopers'],
  maxVideosPerChannel: 5,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach(v => console.log(v.publishedAt, v.channelTitle, '-', v.title));
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `new_upload_alert.py` for monitor mode).

## Use cases
- New-upload alerts: schedule a run with `onlyNew: true` and a `monitorId`; each run returns only new videos.
- Content and SEO research: track what a set of channels publishes and how fast views grow.
- AI agents and RAG: "what did these channels post this week?" in one call.
- Media monitoring: follow news, product and education channels without the YouTube Data API quota.

## Input (main fields)
- `channels`: channel URLs, ids, `@handles`, playlist URLs or ids, or feed URLs.
- `maxVideosPerChannel` (1 to 15), `publishedAfter` (`2026-11-01` or `7 days`), `keywords`, `excludeShorts`, `maxItems`.
- `onlyNew` and `monitorId`: monitor mode.

## Pricing example
Pay per result: $0.0009 per video. 1,000 videos cost $0.90. The 10-video run above cost $0.0001 in platform usage. In
monitor mode you pay only for new videos; channels that fail are free; `maxItems` caps spend.

## Notes
Reads YouTube's public channel feeds: video metadata only, no comments, no viewer data, no transcripts.

## Related
- [Google News RSS API](https://apify.com/loamy_barista/google-news-rss-api) for news coverage of the same topics
- [URL to Markdown API](https://apify.com/loamy_barista/url-to-markdown) for fetching linked pages as Markdown

If this saved you time, a short review on the Store page helps others find it.
