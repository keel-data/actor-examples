import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/email-domain-verifier").call(run_input={
    "emails": ["info@apify.com", "someone@gmial.com", "test@mailinator.com"],
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["email"], row["verdict"], row["score"], row["reason"])
