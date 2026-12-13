import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/wayback-snapshot-monitor').call({
  urls: ['https://apify.com/pricing'],
  outputMode: 'snapshots',
  onlyChanges: true,
  maxSnapshotsPerUrl: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const s of items) console.log(s.capturedAt, s.statusCode, s.changeType, s.snapshotUrl);
