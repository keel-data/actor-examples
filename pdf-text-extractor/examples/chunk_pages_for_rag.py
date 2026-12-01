"""Split extracted PDF text into one chunk per page, keeping the page number for citations."""
import os
import re
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/pdf-text-extractor").call(run_input={
    "pdfUrls": ["https://www.rfc-editor.org/rfc/rfc9083.pdf"],
    "maxPagesPerPdf": 10,
})
chunks = []
for pdf in client.dataset(run["defaultDatasetId"]).iterate_items():
    if pdf["status"] != "ok":
        continue
    parts = re.split(r"--- page (\d+) ---\n", pdf["text"])
    for page, body in zip(parts[1::2], parts[2::2]):
        chunks.append({"source": pdf["url"], "page": int(page), "text": body.strip()})
print(len(chunks), "chunks; first:", chunks[0]["source"], "page", chunks[0]["page"])
