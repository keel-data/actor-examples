"""List which PDFs have no text layer, so only those go to a paid OCR service."""
import os
from apify_client import ApifyClient

urls = ["https://www.irs.gov/pub/irs-pdf/fw9.pdf", "https://www.rfc-editor.org/rfc/rfc9083.pdf"]
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/pdf-text-extractor").call(run_input={"pdfUrls": urls, "maxCharsPerPdf": 200})
for pdf in client.dataset(run["defaultDatasetId"]).iterate_items():
    verdict = "needs OCR" if pdf["likelyScanned"] else "has text"
    print(pdf["url"], pdf["pageCount"], "pages:", verdict)
