import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/website-tech-stack-detector').call({
  websites: ['apify.com', 'allbirds.com', 'wordpress.org'],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) console.log(row.domain, row.status, row.technologies);
