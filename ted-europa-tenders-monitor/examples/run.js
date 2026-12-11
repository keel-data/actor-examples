import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/ted-europa-tenders-monitor').call({
  cpvCodes: ['72000000'],
  countries: ['DEU', 'AUT'],
  onlyOpenDeadlines: true,
  maxItems: 200,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const t of items) console.log(t.noticeId, t.buyerCountry, t.deadlineDate, t.daysUntilDeadline, t.buyerName);
