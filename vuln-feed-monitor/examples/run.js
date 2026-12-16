import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
// CVEs CISA added to its Known Exploited Vulnerabilities catalog in the last 30 days.
const run = await client.actor("loamy_barista/vuln-feed-monitor").call({
  mode: "kev",
  lookbackDays: 30,
  maxItems: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const r of items) console.log(r.cveId, r.severity, r.kevDueDate, r.vendors);
