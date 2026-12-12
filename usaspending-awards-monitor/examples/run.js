import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/usaspending-awards-monitor').call({
  keywords: ['cybersecurity'],
  agencies: ['DOD'],
  minAmount: 1000000,
  daysBack: 30,
  maxItems: 100,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const a of items) console.log(a.awardId, a.recipientName, a.awardAmount, a.awardingSubAgency, a.endDate);
