import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/forexfactory-calendar-monitor').call({
  currencies: ['USD'],
  impacts: ['High', 'Medium'],
  maxItems: 40,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const e of items) console.log(e.datetimeUtc, e.currency, e.impact, e.title, e.forecast, e.previous);
