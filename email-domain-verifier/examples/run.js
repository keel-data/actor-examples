import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/email-domain-verifier').call({
  emails: ['info@apify.com', 'someone@gmial.com', 'test@mailinator.com'],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) console.log(row.email, row.verdict, row.score);
