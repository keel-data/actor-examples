import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/us-business-registry-kyb-monitor').call({
  states: ['CO', 'NY', 'CT', 'OR'],
  registeredWithinDays: 7,
  maxResultsPerState: 25,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const e of items) console.log(e.state, e.entityName, e.status, e.registrationDate);
