# Dedup datasets run failed with a permissions error: a fix that works

Keel Data built the Actor in this guide: https://apify.com/loamy_barista/dataset-merge-dedupe

If your Apify dataset deduplication run ends FAILED with an insufficient-permissions or 403 style error when it reads datasets made by other runs, this page shows the likely cause and an Actor that takes the same input and ran under limited permissions without failing in our tests.

## What the public numbers show
Apify Store stats for the last 30 days, pulled 2026-12-17 from the public API: `lukaskrivka/dedup-datasets-limited-permissions` had 1,847 runs, 1,159 FAILED, 3 TIMED-OUT and 681 SUCCEEDED (62.9 percent failed or timed out). `lukaskrivka/dedup-datasets` (full permissions) had 3,140 runs, 51 FAILED (1.6 percent). We do not have their run logs.

## Likely cause (our reading, not confirmed)
Per Apify's permissions documentation, an Actor with limited permissions can open only the storages that reach it through a storage-picker input field. In the public input schema of the limited-permissions dedup Actor the dataset ID fields are plain text, so a dataset made by another run may be refused. In Dataset Merge and Dedupe the dataset ID fields are storage pickers, so the datasets you pass come with read access.

## Tested on the platform
Run `FRKsYgiyi4HlO7UUQ`, 2026-12-17, started by API under limited permissions: two datasets from separate runs of another Actor (60 rows each), deduped on one field. SUCCEEDED in 3.2 seconds: 120 rows read, 60 unique, 60 duplicates, 60 rows written, platform cost $0.00023. An earlier run on 2026-12-16 (`1jURPpdEHfa1QClFi`) used their style of input with an output dataset and succeeded in 3.5 seconds.

## Run it
```json
{"datasetIds": ["<dataset id A>", "<dataset id B>"], "fields": ["url"], "output": "unique-items"}
```
Field names such as `datasetIds`, `fields`, `output`, `fieldsToLoad`, `appendDatasetIds` and `outputDatasetId` match the Actor you are switching from, so existing inputs usually run unchanged.

Price: $0.0002 per output row (10,000 unique rows = $2.00) plus $0.00005 per run start. Removed duplicates and failed runs are not charged.

Task pages: [Deduplicate an Apify dataset](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-apify-dataset-by-key-field), [Merge multiple Apify datasets](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/dedupe-company-list-by-domain), [Only new items since last run](https://apify.com/loamy_barista/dataset-merge-dedupe/examples/only-new-items-since-last-run).

Web version: https://keel-data-actor-guides.static.hf.space/dedup-datasets-run-failed-insufficient-permissions.html
