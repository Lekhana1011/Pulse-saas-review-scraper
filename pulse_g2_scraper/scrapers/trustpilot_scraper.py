import requests
from bs4 import BeautifulSoup
from dateparser import parse as parse_date

BASE_URL = "https://www.trustpilot.com/review/{}?page={}"

def scrape_trustpilot(company, start_date, end_date):
    start = parse_date(start_date)
    end = parse_date(end_date)

    page = 1
    results = []

    while True:
        url = BASE_URL.format(company, page)
        print("Scraping:", url)

        response = requests.get(url, headers={
            "User-Agent": "Mozilla/5.0"
        })

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        reviews = soup.find_all("article")
        if not reviews:
            print("No reviews on this page. Stopping…")
            break


        if not reviews:
            break

        for r in reviews:
            date_tag = r.find("time")
            if not date_tag:
                continue

            review_date = parse_date(date_tag["datetime"])

            # Convert everything to DATE only (no timezone issues)
            review_date = review_date.date()
            start_d = start.date()
            end_d = end.date()

            if not (start_d <= review_date <= end_d):
                continue


            title_tag = r.find("h2")
            title = title_tag.text.strip() if title_tag else "No Title"

            body_tag = r.find("p")
            body = body_tag.text.strip() if body_tag else ""

            results.append({
                "title": title,
                "review": body,
                "date": str(review_date)

            })

        page += 1

    return results
