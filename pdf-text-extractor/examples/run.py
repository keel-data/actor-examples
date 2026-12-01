import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/pdf-text-extractor").call(run_input={
    "pdfUrls": ["https://www.irs.gov/pub/irs-pdf/fw9.pdf"],
    "maxCharsPerPdf": 5000,
})
for pdf in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(pdf["fileName"], pdf["pageCount"], "pages,", pdf["wordCount"], "words")
    print(pdf["text"][:300])
