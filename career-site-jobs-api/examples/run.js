// Remote data engineer jobs from company career sites. Set APIFY_TOKEN first.
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/career-site-jobs-api').call({
  keywords: ['data engineer'],
  remoteOnly: true,
  maxItems: 15,
  descriptionMaxLength: 0,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const j of items) console.log(`${j.company} | ${j.title} | ${j.location} | ${j.applyUrl}`);
