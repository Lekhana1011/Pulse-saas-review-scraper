import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import dateparser


def scrape_g2(company, start_date, end_date):

    start = datetime.strptime(start_date, "%Y-%m-%d").date()
    end = datetime.strptime(end_date, "%Y-%m-%d").date()

    options = Options()
    #options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")

    service = Service()
    driver = webdriver.Chrome(service=service, options=options)

    all_reviews = []
    page = 1

    while True:
        url = f"https://www.g2.com/products/{company}/reviews?page={page}"
        print(f"Opening: {url}")
        driver.get(url)

        # Try accepting cookies popup
        try:
            WebDriverWait(driver, 6).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Accept') or contains(., 'Agree')]"))
            ).click()
            print("Cookie popup closed")
        except:
            pass

        # Wait for page to load
        time.sleep(3)

        # Scroll to load lazy content
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # G2 review wrappers
        review_cards = soup.select("article[data-controller='review'], div.review, div.review-card")

        if not review_cards:
            print("Still no visible review HTML… stopping.")
            break

        print(f"Found {len(review_cards)} reviews on this page")

        for r in review_cards:
            try:
                title = r.select_one("h3, .review-card__title")
                title = title.get_text(strip=True) if title else "No Title"

                body = r.select_one("p")
                body = body.get_text(" ", strip=True) if body else "No Review Text"

                date_el = r.select_one("time")
                date_text = date_el.get_text(strip=True) if date_el else None
                review_date = dateparser.parse(date_text).date() if date_text else None

                if not review_date:
                    continue

                if not (start <= review_date <= end):
                    continue

                rating_el = r.select_one("span[aria-label*='stars']")
                rating = rating_el["aria-label"][0] if rating_el and "aria-label" in rating_el.attrs else None

                all_reviews.append({
                    "title": title,
                    "review": body,
                    "date": str(review_date),
                    "rating": rating
                })

            except:
                continue

        page += 1
        time.sleep(2)

    driver.quit()
    return all_reviews










