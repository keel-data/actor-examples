import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('loamy_barista/pdf-text-extractor').call({
  pdfUrls: ['https://www.irs.gov/pub/irs-pdf/fw9.pdf'],
  maxCharsPerPdf: 5000,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const pdf of items) console.log(pdf.fileName, pdf.pageCount, 'pages');
