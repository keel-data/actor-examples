# Dedupe after a scraper run on Apify (Integrations tab)

Keel Data built the Actor in this guide: https://apify.com/loamy_barista/dataset-merge-dedupe

Apify's own dedupe tutorial adds a dedupe Actor as an integration: run a scraper, connect the dedupe Actor, pass the finished run's dataset, output only new items. This page shows that setup with Dataset Merge and Dedupe, an Actor built by Keel Data, and numbers from real runs on our account.

## Set it up
1. Open the scraper you want to clean up, go to its Integrations tab and choose Connect Actor.
2. Pick loamy_barista/dataset-merge-dedupe and trigger it on Run succeeded.
3. In the Dataset IDs field type exactly {{resource.defaultDatasetId}}. Apify replaces it with the dataset of the run that just finished.
4. In Fields to dedupe on, list the key that identifies a row (for example url or id). To receive only rows you have not seen before, also turn on onlyNew and give a monitorId.
5. Save. Every finished scraper run now produces a clean dataset in the dedupe run.

Dataset IDs field and options:
```json
{"datasetIds": ["{{resource.defaultDatasetId}}"], "fields": ["url"], "onlyNew": true, "monitorId": "my-scraper"}
```

Put the variable in the Dataset IDs field, not only in the webhook payload. Measured on the platform on 2026-12-18 under limited permissions: the same dataset ID succeeded when it was passed in the Dataset IDs field (run riSkIGtgVZtxPeKm1, 100 rows read) and was refused with Insufficient permissions for the dataset when it was passed only in the webhook payload.

## Tested on the platform
Tested on 2026-12-19 from our own account (we ran the two steps by API; the Integrations tab itself needs the Console, which we did not click through). Step one: CVE and CISA KEV Monitor (run Ymp5h8uxX7vPr6Ox7) wrote its dataset XGijH5jV3tenLP0QL. Step two: Dataset Merge and Dedupe read that dataset with the input below, twice with the same monitorId.
```json
{"datasetIds": ["XGijH5jV3tenLP0QL"], "fields": ["cveId"], "onlyNew": true, "monitorId": "guide-demo-1219", "output": "unique-items"}
```
First run: 8 rows read, 8 new, 8 written. Second run with the same monitorId: 8 rows read, 0 new, 0 written. RUN_SUMMARY excerpts:
```json
{"rowsPushed": 8, "loaded": 8, "unique": 8, "duplicates": 0, "seenBefore": 0, "onlyNew": true, "monitorKeysStored": 8}
{"rowsPushed": 0, "loaded": 8, "unique": 0, "duplicates": 0, "seenBefore": 8, "onlyNew": true, "monitorKeysStored": 8}
```
Price: $0.0002 per output row (10,000 unique rows = $2.00) plus $0.00005 per run start. Removed duplicates and failed runs are not charged. The first dedupe run (SML9iiGBwTs1WxiXm) used $0.00026 of platform usage and the second (Ylwcpz0I0W3hFbj60), which found nothing new, used $0.00022.

Task pages: [Deduplicate an Apify dataset](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-apify-dataset-by-key-field), [Only new items since last run](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/only-new-items-since-last-run), [Only new items across daily scraper runs](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/only-new-items-across-daily-scraper-runs).

Related: [Only new items from a scheduled scraper](dataset-merge-dedupe-only-new-items.md), [Dedup datasets run failed with a permissions error](dedup-datasets-run-failed-insufficient-permissions.md).

Web version: https://keel-data-actor-guides.static.hf.space/dedupe-after-a-scraper-run-on-apify.html
