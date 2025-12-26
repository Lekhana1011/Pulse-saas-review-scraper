## Pulse Coding Assignment – SaaS Review Scraper

The goal was to build a script that can scrape SaaS product reviews for a specific company within a given time period and output them in a clean JSON format.

## What I Successfully Built

I built a fully working review scraper using Trustpilot.
-It accepts:
  -company domain
  -start date
  -end date
-Goes through multiple review pages
-Stops automatically when there are no more reviews
-Filters reviews only within the selected date range
-Outputs clean structured JSON

For example, when I scraped HubSpot reviews from Jan 2024 — Dec 2024, the scraper collected:

-47 valid real reviews, stored in:
output/reviews.json

-So the main functionality of scraping + filtering + exporting works completely.

## G2 & Capterra Challenges

I did attempt G2 and Capterra, and I kept my implementation structure for them.

However, both platforms have extremely strong protection against scraping.
Here’s what I faced:

# Why G2 is Difficult

G2 does not just serve static HTML reviews.
It:
-loads reviews dynamically with JavaScript
-blocks automated/headless browsers
-sometimes forces user interaction or login
-detects Selenium behavior
-hides review HTML if it detects bots
So even when the page opens, the review content simply doesn’t load.

# Why Capterra is Difficult

Capterra also has strict scraping barriers including:
-heavy bot protection
-dynamic content loading
-rate limitations
-script blocking
So it requires much more advanced infrastructure.

## Realistic Understanding

A production-grade scraper for G2/Capterra normally requires:

-browser automation
-fingerprint spoofing
-paid rotating proxies
-captcha solving
-session management

That’s beyond what’s practical in a short assignment timeline, but I designed my script in a modular way so these can be added later easily.

## Project Structure

I kept the code clean and easy to understand:

main.py
scrapers/
   trustpilot_scraper.py
   capterra_scraper.py
   g2_scraper.py
output/
   reviews.json
   sample_reviews.json
README.md

-main.py controls input + routing
-each platform has its own scraper file
-outputs are stored neatly

## How to Run

Install dependencies:

pip install requests beautifulsoup4 dateparser selenium

Run:
python main.py <source> <company> <start-date> <end-date>

Example:
python main.py trustpilot hubspot.com 2024-01-01 2024-12-31

JSON file will be created in:
output/reviews.json

Sample output format:

[
  {
    "title": "I signed up for a free test…",
    "review": "Full review text...",
    "date": "2024-11-13"
  }
]

## If I Had More Time

I would love to:
-Add G2 & Capterra with proxy + bot evasion
-Add sentiment analysis (positive / negative summary)
-Export to CSV / Excel
-Add a simple UI
-Possibly build an API endpoint

## Summary

Even with the security limitations of G2 and Capterra, I built a fully working review scraper that:

-Takes input parameters
-Handles pagination
-Filters by date
-Outputs structured JSON
-Successfully scrapes a real SaaS review platform (Trustpilot)
-Is modular and extendable

## This assignment helped me demonstrate:

-real web scraping problem solving
-Python skills
-handling real-world constraints
-writing clean, understandable code