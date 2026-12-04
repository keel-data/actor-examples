"""Keep only addresses worth sending to: drop invalid, flag risky for review."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("loamy_barista/email-domain-verifier").call(run_input={
    "csvUrl": "https://example.com/leads.csv",
    "emailField": "email",
})
rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
keep = [r["email"] for r in rows if r["verdict"] == "valid"]
review = [(r["email"], r["didYouMean"]) for r in rows if r["verdict"] == "risky"]
print(len(keep), "valid;", len(review), "to review")
