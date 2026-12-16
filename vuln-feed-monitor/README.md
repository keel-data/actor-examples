# CVE and CISA KEV Monitor: exploited vulnerabilities feed (Apify Actor examples)

Get new CVEs from the NVD as flat JSON, each row already joined with CISA Known Exploited Vulnerabilities (KEV) status and
the FIRST EPSS exploit probability. Schedule it daily with `onlyNew` and you get only CVEs you have not seen, plus any older
CVE that CISA has just added to KEV. Sources are public government and non-profit feeds (NVD, CISA, FIRST). No key, no
proxy, no login, no personal data.

Built by Keel Data. Store page: https://apify.com/loamy_barista/vuln-feed-monitor

**Cost: $0.001 per CVE returned** (1,000 CVEs = $1.00) plus $0.00005 per run start. Empty and failed runs are charged only the start event.

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/vuln-feed-monitor` as a remote MCP server URL in any MCP client.

## Sample output
Real output from a platform run on 2026-12-16 (run i7ZiuU8lb2xNVM7E4, status SUCCEEDED, platform usage $0.0002, 2.9 s).
Input: `{"mode": "kev", "lookbackDays": 30, "maxItems": 5, "descriptionMaxLength": 160}`. It returned the 5 newest CVEs CISA
added to KEV in the last 30 days. All 34 fields for these rows: [sample-output.json](sample-output.json).

| CVE | Vendor | Severity and CVSS | Added to KEV | EPSS |
|---|---|---|---|---|
| CVE-2026-131524 | Cisco | CRITICAL 10 | 2026-12-16 | null (not scored yet) |
| CVE-2026-142383 | Fortinet | CRITICAL 9.8 | 2026-12-16 | 0.02469 |
| CVE-2026-145705 | Microsoft, Siemens | HIGH 7.5 | 2026-12-16 | 0.76908 |
| CVE-2026-120017 | SAP_SE | CRITICAL 10 | 2026-12-16 | 0.0044 |
| CVE-2026-86934 | Claris | CRITICAL 9.1 | 2026-12-16 | 0.00315 |

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/vuln-feed-monitor").call(run_input={
    "mode": "kev",
    "lookbackDays": 30,
    "maxItems": 20,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["cveId"], row["severity"], row["kevDueDate"], row["vendors"])
```
More: [examples/run.py](examples/run.py), [examples/daily_alert.py](examples/daily_alert.py).

## JavaScript
```javascript
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("loamy_barista/vuln-feed-monitor").call({
  mode: "kev",
  lookbackDays: 30,
  maxItems: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const r of items) console.log(r.cveId, r.severity, r.kevDueDate, r.vendors);
```
More: [examples/run.js](examples/run.js).

## Daily alert for your stack
Schedule with this input (cron `0 6 * * *` in the Apify Console, or use the API). `onlyNew` remembers what the monitor already returned under `monitorId`:
```json
{"keywords": ["fortinet", "citrix", "wordpress"], "lookbackDays": 2, "onlyNew": true, "monitorId": "my-stack"}
```
Each row carries `changeType`: `new`, or `added-to-kev` for an older CVE CISA has since listed as exploited.

## Pricing example
Pay per event: $0.001 per CVE returned, $0.00005 per run start. Bronze, Silver and Gold plans get 10%, 20% and 30% off.
A daily monitor that returns 20 new matching CVEs = $0.02 a day. The run above (5 CVEs) cost $0.0002 in platform usage.

## Task pages (open one, check the input, press Start)
- [Daily alert: CVEs newly added to CISA KEV](https://apify.com/loamy_barista/vuln-feed-monitor/examples/daily-alert-cves-exploited-in-the-wild)
- [New critical CVEs from the last 7 days with EPSS](https://apify.com/loamy_barista/vuln-feed-monitor/examples/new-critical-cves-last-7-days)
- [Enrich a list of CVE ids with CVSS, KEV and EPSS](https://apify.com/loamy_barista/vuln-feed-monitor/examples/enrich-cve-ids-with-kev-and-epss)
- [Daily alert: new CVEs for a vendor or product](https://apify.com/loamy_barista/vuln-feed-monitor/examples/daily-alert-new-cves-for-a-vendor-or-product)
- [CVEs with high exploit probability: patch first](https://apify.com/loamy_barista/vuln-feed-monitor/examples/cves-with-high-exploit-probability-to-patch-first)

## Pairs well with
- [dataset-merge-dedupe](../dataset-merge-dedupe): merge alert runs from several watch lists and keep one row per CVE.
- [ted-europa-tenders-monitor](../ted-europa-tenders-monitor): another public-feed monitor with the same `onlyNew` pattern.

Example code in this folder is MIT licensed.
