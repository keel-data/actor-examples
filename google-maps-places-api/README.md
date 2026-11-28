# Google Maps Scraper API: business listings, phones, websites and ratings as JSON (Apify Actor examples)

Search Google Maps the way you would in the browser ("dentists in Denver, CO") and get one clean JSON row per business
listing: name, category, full address, phone, website, rating, coordinates, plus code and place ID. Business listings
only: no reviewer names and no review text. Useful for lead lists, local SEO research and AI agents that need local
business data. It also accepts the input names of other Google Maps scrapers (`searchStringsArray`,
`locationQuery`, `maxCrawledPlacesPerSearch`), so switching takes one minute.

Built by Keel Data. Store page: https://apify.com/loamy_barista/google-maps-places-api

## Sample output
Real output from a platform run on 2026-11-28 (run OCT7OYJx7DszBGOPD): `dentists in Denver, CO`, 10 places, place
pages on. The run took 25 seconds and cost $0.0042 in platform usage. Five rows are in
[sample-output.json](sample-output.json).

| Rank | Name | Category | Rating | Phone |
|---|---|---|---|---|
| 1 | Emergency Dental of Denver | Emergency dental service | 4.8 | (303) 529-8411 |
| 2 | The Denver Dentists | Dentist | 4.5 | (303) 847-4779 |
| 3 | Icon Dental | Dentist | 4.6 | (720) 645-2153 |
| 4 | RiNo Dental | Dentist | 4.8 | (303) 292-3120 |
| 5 | OG Dental | Dentist | 4.9 | (720) 679-8577 |
| 6 | Midtown Dental | Dentist | 4.8 | (720) 780-9321 |
| 7 | Downing Street Dental | Dentist | 4.9 | (303) 219-6408 |
| 8 | Denver Place Dentistry | Dentist | 4.8 | (303) 529-8530 |
| 9 | Open and Affordable Dental Denver West | Dentist | 4.8 | (303) 936-6188 |
| 10 | Metropolitan Dental Care | Dentist | 4.9 | (303) 534-2626 |

First row:

```json
{
 "searchQuery": "dentists in Denver, CO",
 "rank": 1,
 "name": "Emergency Dental of Denver",
 "category": "Emergency dental service",
 "address": "4200 E 8th Ave #200",
 "fullAddress": "4200 E 8th Ave #200, Denver, CO 80220",
 "rating": 4.8,
 "reviewsCount": null,
 "priceLevel": null,
 "openStatus": null,
 "phone": "(303) 529-8411",
 "website": "https://emergencydentalofdenver.com/",
 "description": null,
 "latitude": 39.7592942,
 "longitude": -104.936067,
 "plusCode": "Q357+PH Denver, Colorado",
 "placeId": "ChIJCZO2gpl-bIcRtPmBMIHogs8",
 "cid": "14952769354385717684",
 "url": "https://www.google.com/maps/place/Emergency+Dental+of+Denver/data=!4m7!3m6!1s0x876c7e9982b69309:0xcf82e8813081f9b4!8m2!3d39.7592942!4d-104.936067!16s%2Fg%2F11c6rjfp7h!19sChIJCZO2gpl-bIcRtPmBMIHogs8",
 "detailsScraped": true,
 "scrapedAt": "2026-11-28T23:09:50.516008Z"
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/google-maps-places-api").call(run_input={
    "queries": ["dentists in Denver, CO"],
    "maxPlacesPerQuery": 10,
    "includeDetails": True,
})
for place in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(place["rank"], place["name"], "|", place["phone"], "|", place["website"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/google-maps-places-api').call({
  queries: ['dentists in Denver, CO'], maxPlacesPerQuery: 10, includeDetails: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length, 'places');
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `leads_with_website.py`).

## Input (main fields)
- `queries`: searches as typed into Google Maps, one per line. Optional `location` is added to every search.
- `maxPlacesPerQuery`: listings per search (up to about 120). `maxItems` caps the whole run and its charges.
- `includeDetails`: opens each place page for phone, website, full address and plus code (slower, use 4096 MB).
  Off by default: list data only, 20 places in about 25 seconds.
- `placeMinimumStars`, `website`, `skipClosedPlaces`: free filters.
- `language`: interface language code (default `en`).

## Pricing example
Pay per event: $0.0028 per place plus a $0.00005 start event per GB of memory. 1,000 places cost about $2.80. The
10-place run above was charged 10 place events.

## Use from AI agents
The Actor works through Apify's hosted MCP server (https://mcp.apify.com). Minimal call:
`{"queries": ["coffee shops in Austin, TX"], "maxPlacesPerQuery": 10}`.

## Notes
Public business listings only. Reviewer data is never part of the output. Fields Google does not show for a
listing come back as `null`.

## Related
- [Website Tech Stack Detector](https://apify.com/loamy_barista/website-tech-stack-detector)
- [URL to Markdown](https://apify.com/loamy_barista/url-to-markdown)
- [Google News RSS API](https://apify.com/loamy_barista/google-news-rss-api)

If this saved you time, a short review on the Store page helps others find it.
