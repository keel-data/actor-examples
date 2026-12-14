import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/oddsportal-results-odds-monitor').call({
  leagues: ['football/england/premier-league', 'football/spain/laliga'],
  matchStatus: 'finished',
  maxItems: 100,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const m of items) console.log(m.matchDate, m.homeTeam, m.result, m.awayTeam, m.favouriteWon);
