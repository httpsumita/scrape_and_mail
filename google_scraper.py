 # Get businesses (using browser scraping)
# google_scraper.py
import requests
from bs4 import BeautifulSoup
import sqlite3
from config import DB_NAME

def scrape_businesses(industry, location):
    """
    Dummy Google scraping function (replace with actual API/scraper).
    """
    print(f"Scraping businesses for {industry} in {location}...")

    # Example simulated results
    results = [
        {"name": "Zesframe", "email": "sumita@zesframe.com", "industry": industry, "location": location},
        {"name": "Beta Digital Agency", "email": "httpsumita@gmail.com", "industry": industry, "location": location},
    ]

    # Save to DB
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    for r in results:
        cursor.execute("INSERT INTO prospects (name, industry, location, email) VALUES (?, ?, ?, ?)",
                       (r["name"], r["industry"], r["location"], r["email"]))
    conn.commit()
    conn.close()
    print(f"Found {len(results)} businesses.")

    return results
