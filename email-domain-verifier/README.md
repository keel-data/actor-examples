# Email Verifier API: bulk MX, disposable and typo check (Apify Actor examples)

Check a list of email addresses before you send to it. Each address returns a verdict (`valid`, `risky`, `invalid`,
`unknown`), a 0-100 score and a plain reason, from syntax, MX records, null MX, disposable domains, role addresses,
free providers, mistyped domains and SPF/DMARC. It never opens an SMTP connection or probes a mailbox, so it is a cheap
first pass that removes addresses that can never be delivered.

Built by Keel Data. Store page: https://apify.com/loamy_barista/email-domain-verifier

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/email-domain-verifier` as a remote MCP server URL in any MCP client.

**Start with a ready-made example:**
- [Clean a lead list: find emails that will bounce](https://apify.com/loamy_barista/email-domain-verifier/examples/clean-a-lead-list-before-cold-outreach)
- [Signup list check: typos and throwaway emails](https://apify.com/loamy_barista/email-domain-verifier/examples/signup-list-typo-and-throwaway-email-check)
- [Pre-filter emails before a paid SMTP verifier](https://apify.com/loamy_barista/email-domain-verifier/examples/prefilter-emails-before-a-paid-smtp-verifier)

## Sample output
Real output from a platform run on 2026-12-04 (run 3mTxHUCVMM5JRrTxd, default demo input of 7 addresses, usage $0.00022).
Full sample: [sample-output.json](sample-output.json).

| email | verdict | score | reason |
|---|---|---|---|
| info@apify.com | valid | 75 | role address (shared inbox, not a person) |
| support@stripe.com | valid | 75 | role address (shared inbox, not a person) |
| someone@gmial.com | risky | 10 | looks like a typo of gmail.com; disposable (throwaway) email domain |
| test@mailinator.com | risky | 10 | disposable (throwaway) email domain |
| hello@keel-nonexistent-domain-7781.com | invalid | 0 | domain does not exist (NXDOMAIN) |
| user@example.com | invalid | 0 | domain publishes a null MX record: it accepts no email |
| not-an-email | invalid | 0 | syntax: must contain exactly one @ |

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/email-domain-verifier").call(run_input={
    "emails": ["info@apify.com", "someone@gmial.com", "test@mailinator.com"],
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["email"], row["verdict"], row["score"], row["reason"])
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/email-domain-verifier').call({
  emails: ['info@apify.com', 'someone@gmial.com', 'test@mailinator.com'],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) console.log(row.email, row.verdict, row.score);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `clean_list.py`).

## Input (main fields)
- `emails`: addresses to check; empty runs a 7-address demo.
- `datasetId` and `emailField`: read emails from another Apify dataset.
- `csvUrl`: public CSV or text file.
- `checkSpfDmarc`, `includeInvalid`, `maxItems` (spend cap).

## Pricing example
Pay per event: $0.0006 per email checked. Syntax errors, duplicates and DNS failures are free. 10,000 emails cost $6.00.
The demo run above cost $0.00022 in platform usage.

## Related
- [Website Contact Info API](https://apify.com/loamy_barista/website-contact-info-api)
- [Dataset Merge and Dedupe](https://apify.com/loamy_barista/dataset-merge-dedupe)

If this saved you time, a short review on the Store page helps others find it.
