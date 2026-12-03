import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/youtube-channel-feed-monitor').call({
  channels: ['https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw'],
  maxVideosPerChannel: 5,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach(v => console.log(v.publishedAt, v.channelTitle, v.title, v.url));
