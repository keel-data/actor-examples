# PDF to Text API: extract text from PDF URLs for AI and RAG (Apify Actor examples)

Send public PDF URLs, get back the text plus page count, title, subject, creation and modification dates, word count
and a scanned-page flag. One row per PDF, text split with `--- page N ---` markers so RAG chunks keep page citations.
No browser and no OCR engine, so runs are fast and cheap. Flat price per PDF, no per-page fee; failed URLs are free.

Built by Keel Data. Store page: https://apify.com/loamy_barista/pdf-text-extractor

**Use it from an AI agent (MCP):** add `https://mcp.apify.com/?tools=loamy_barista/pdf-text-extractor` as a remote MCP server URL in any MCP client; the Actor then appears as one tool.

**Start with a ready-made example:**
- [Research paper PDFs to text for RAG](https://apify.com/loamy_barista/pdf-text-extractor/examples/research-paper-pdfs-to-text-for-rag)
- [Extract text from government form PDFs](https://apify.com/loamy_barista/pdf-text-extractor/examples/government-form-pdfs-to-text)
- [Turn technical standards and RFC PDFs into text](https://apify.com/loamy_barista/pdf-text-extractor/examples/technical-standards-pdfs-to-text)

## Sample output
Real output from a platform run on 2026-12-01 (default input, `maxCharsPerPdf` 1500, so `textTruncated` is true on the
longer files). Full sample: [sample-output.json](sample-output.json).

| PDF | Pages | Words (in returned text) | Scanned? | Created |
|---|---|---|---|---|
| IRS Form W-9 (irs.gov) | 6 | 245 | false | 2024-03-06 |
| RFC 9083 (rfc-editor.org) | 81 | 226 | false | 2021-06-11 |
| W3C dummy.pdf | 1 | 7 | false | 2007-02-23 |

```json
{
  "url": "https://www.irs.gov/pub/irs-pdf/fw9.pdf",
  "status": "ok",
  "error": null,
  "fileName": "fw9.pdf",
  "fileSizeBytes": 140815,
  "pageCount": 6,
  "pagesExtracted": 6,
  "emptyPages": 0,
  "likelyScanned": false,
  "title": "Form W-9 (Rev. March 2024)",
  "subject": "Request for Taxpayer Identification Number and Certification",
  "creatorTool": "Designer 6.5",
  "pdfVersion": "1.7",
  "createdAt": "2024-03-06T13:18:13Z",
  "isEncrypted": false,
  "charCount": 1500,
  "textTruncated": true,
  "text": "--- page 1 ---\nForm W-9\n(Rev. March 2024)\nRequest for Taxpayer\nIdentification Nu..."
}
```

## Python
```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/pdf-text-extractor").call(run_input={
    "pdfUrls": ["https://www.rfc-editor.org/rfc/rfc9083.pdf"],
    "maxCharsPerPdf": 20000,
})
for pdf in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(pdf["title"], pdf["pageCount"], "pages", "scanned" if pdf["likelyScanned"] else "text layer")
```

## JavaScript
```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/pdf-text-extractor').call({
  pdfUrls: ['https://www.rfc-editor.org/rfc/rfc9083.pdf'],
  maxCharsPerPdf: 20000,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items[0].title, items[0].pageCount);
```

More scripts: [examples/](examples/) (`run.py`, `run.js`, `chunk_pages_for_rag.py`, `find_scanned_pdfs.py`).

## Ready-made task examples
Open one on the Store, check the input, click Start:
- [Research paper PDFs to text for RAG](https://apify.com/loamy_barista/pdf-text-extractor/examples/research-paper-pdfs-to-text-for-rag)
- [Extract text from government form PDFs](https://apify.com/loamy_barista/pdf-text-extractor/examples/government-form-pdfs-to-text)
- [Turn technical standards and RFC PDFs into text](https://apify.com/loamy_barista/pdf-text-extractor/examples/technical-standards-pdfs-to-text)
- [Check which PDFs need OCR before you pay for it](https://apify.com/loamy_barista/pdf-text-extractor/examples/check-pdfs-for-scanned-pages-before-ocr)

## Input (main fields)
- `pdfUrls`: direct links to PDF files.
- `maxPagesPerPdf`: only the first N pages (0 = all).
- `maxCharsPerPdf`: cut the text to fit an LLM context window; `textTruncated` shows when it applied.
- `pageSeparator`: `pageMarker`, `formFeed` or `blankLine`.
- `maxFileSizeMb`, `includeFailedUrls`, `respectRobotsTxt`, `maxItems` (spend cap).

## Pricing example
Pay per event: $0.0035 per PDF extracted, whatever its page count, plus a small start fee. Failed, not-a-PDF and
password-protected URLs are free. The run above (3 PDFs, 88 pages) cost $0.00029 in platform usage; 1,000 PDFs list at
$3.50, less on paid Apify plans.

## Use from AI agents
Works through Apify's hosted MCP server (https://mcp.apify.com). Minimal call:
`{"pdfUrls": ["https://example.com/report.pdf"], "maxCharsPerPdf": 20000}`. Output is a flat JSON array with a stable
field list; check `status` before reading `text`.

## Notes
Text-layer PDFs only. Image-only scans return empty text with `likelyScanned: true` (use that flag to decide what needs
OCR). Reads only the URLs you supply, honors robots.txt by default, and does not return the PDF Author field.

## Related
- [URL to Markdown](https://apify.com/loamy_barista/url-to-markdown)
- [Website Tech Stack Detector](https://apify.com/loamy_barista/website-tech-stack-detector)
- [ATS Job Board Scraper](https://apify.com/loamy_barista/ats-job-board-scraper)

If this saved you time, a short review on the Store page helps others find it.
