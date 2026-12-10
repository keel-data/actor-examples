import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/dexscreener-pairs-api').call({
  mode: 'newListings',
  chains: ['solana'],
  minLiquidityUsd: 10000,
  maxItems: 15,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items) console.log(p.chainId, p.baseTokenSymbol, p.priceUsd, p.liquidityUsd, p.pairAgeHours);
