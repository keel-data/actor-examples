import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/website-contact-info-api').call({
  websites: ['apify.com', 'hubspot.com'],
  maxPagesPerSite: 5,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach(s => console.log(s.domain, s.primaryEmail, s.primaryPhone, s.linkedin));
