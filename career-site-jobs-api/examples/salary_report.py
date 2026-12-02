"""Print published salary ranges for jobs that match a title keyword. Set APIFY_TOKEN first."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/career-site-jobs-api").call(run_input={
    "keywords": ["machine learning"],
    "requireSalary": True,
    "maxItems": 30,
    "descriptionMaxLength": 0,
})
rows = sorted(client.dataset(run["defaultDatasetId"]).iterate_items(), key=lambda j: j["salaryMin"] or 0, reverse=True)
for j in rows:
    print(f'{j["company"]:<20} {j["title"][:50]:<50} {j["salaryMin"]}-{j["salaryMax"]} {j["salaryCurrency"]}')
