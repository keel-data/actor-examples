import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/google-maps-places-api').call({
  queries: ['dentists in Denver, CO'], maxPlacesPerQuery: 10, includeDetails: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items) console.log(p.rank, p.name, '|', p.category, '|', p.rating, '|', p.phone);
