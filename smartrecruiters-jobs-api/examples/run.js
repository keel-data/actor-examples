import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/smartrecruiters-jobs-api').call({
  companies: ['BoschGroup', 'Experian'],
  keyword: 'software engineer',
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const j of items) console.log(j.company, j.title, j.location, j.jobUrl);
