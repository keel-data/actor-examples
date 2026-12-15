import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("loamy_barista/dataset-merge-dedupe").call({
  dataUrls: [
    "https://raw.githubusercontent.com/datasets/country-list/master/data.csv",
    "https://raw.githubusercontent.com/datasets/country-list/master/data.csv",
  ],
  fields: ["Code"],
  ignoreCase: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) console.log(row.Code, row.Name);
