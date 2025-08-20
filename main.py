 # Entry point – runs the workflow

# main.py
from db import init_db
from google_scraper import scrape_businesses
from email_generator import generate_email
from email_sender import send_email

def run_workflow(industry, location):
    init_db()

    # Step 1 – Scrape businesses
    businesses = scrape_businesses(industry, location)

    # Step 2 – Generate emails & send
    for biz in businesses:
        email_text = generate_email(biz["name"], industry, location)
        send_email(biz["email"], "Grow Your Business with a Custom Website", email_text)

if __name__ == "__main__":
    industry = input("Enter industry: ")
    location = input("Enter location: ")
    run_workflow(industry, location)
