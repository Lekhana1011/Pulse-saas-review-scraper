import requests
from bs4 import BeautifulSoup
import dateparser


def scrape_capterra(company, start_date, end_date):
    print("Starting Capterra Scraper...")

    base_url = f"https://www.capterra.com/p/{company}/reviews/?page="

    start = dateparser.parse(start_date)
    end = dateparser.parse(end_date)

    page = 1
    all_reviews = []

    while True:
        url = base_url + str(page)
        print("Scraping:", url)

        res = requests.get(url, headers={
            "User-Agent": "Mozilla/5.0"
        })

        if res.status_code != 200:
            print("Stopped: Invalid company or blocked page")
            break

        soup = BeautifulSoup(res.text, "html.parser")

        reviews = soup.find_all("section")

        if not reviews:
            print("No more reviews. Stopping…")
            break

        for r in reviews:
            title = r.find("h3")
            desc = r.find("p")
            date_tag = r.find("time")

            if not date_tag:
                continue

            review_date = dateparser.parse(date_tag.text.strip())

            if review_date is None:
                continue

            if not (start <= review_date <= end):
                continue

            all_reviews.append({
                "source": "Capterra",
                "title": title.text.strip() if title else "No Title",
                "review": desc.text.strip() if desc else "No Review",
                "date": str(review_date.date()),
            })

        page += 1

    return all_reviews
