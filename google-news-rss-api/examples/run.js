import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/google-news-rss-api').call({
  queries: ['artificial intelligence', 'electric vehicles'],
  timeframe: '1d',
  maxArticlesPerQuery: 10,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const a of items) console.log(a.query, a.rank, a.sourceName, a.title);
