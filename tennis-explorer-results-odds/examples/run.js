import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/tennis-explorer-results-odds').call({
  daysBack: 1,
  type: 'atp-single',
  maxItems: 40,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const m of items) console.log(m.matchDate, m.tournament, m.player1, m.player2, m.score, m.oddsPlayer1, m.oddsPlayer2);
