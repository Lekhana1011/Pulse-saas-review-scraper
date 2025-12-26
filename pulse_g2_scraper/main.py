import sys
import json

from scrapers.g2_scraper import scrape_g2
from scrapers.capterra_scraper import scrape_capterra
from scrapers.trustpilot_scraper import scrape_trustpilot


if len(sys.argv) != 5:
    print("Usage: python main.py <source> <company> <start-date> <end-date>")
    print("Sources: g2 | capterra | trustpilot")
    print("Example: python main.py g2 hubspot 2020-01-01 2025-12-31")
    sys.exit()

source = sys.argv[1].lower()
company = sys.argv[2]
start_date = sys.argv[3]
end_date = sys.argv[4]

if source not in ["g2", "capterra", "trustpilot"]:
    print("Invalid source! Choose: g2 | capterra | trustpilot")
    sys.exit()

print(f"Scraping Source: {source}")
print(f"Company: {company}")
print(f"Date Range: {start_date} to {end_date}")

if source == "g2":
    data = scrape_g2(company, start_date, end_date)

elif source == "capterra":
    data = scrape_capterra(company, start_date, end_date)

else:
    data = scrape_trustpilot(company, start_date, end_date)


if not data:
    print("No reviews found in given date range.")
else:
    print(f"Total Reviews Collected: {len(data)}")

with open("output/reviews.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Done! Check output/reviews.json")





