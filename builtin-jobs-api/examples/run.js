import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/builtin-jobs-api').call({
  searchQueries: ['data engineer'],
  remoteMode: 'remote',
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const j of items) console.log(j.companyName, j.title, j.salaryMin, j.salaryMax, j.jobUrl);
