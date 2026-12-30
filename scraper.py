import time
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(url):

    for attempt in range(1, 6):
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            break
        except (requests.ConnectionError, requests.Timeout):
            if attempt == 5:
                raise
            print("  Connection problem, trying again...")
            time.sleep(5)

    response.encoding = "utf-8"  
    return BeautifulSoup(response.text, "html.parser")


def scrape_category(name, url):
    books = []
    while url:
        soup = get_soup(url)
        for item in soup.select("article.product_pod"):
            books.append({
                "title": item.h3.a["title"],
                "category": name,
                "price": float(item.select_one(".price_color").text.replace("£", "")),
                # class looks like "star-rating Three"
                "rating": RATINGS[item.select_one(".star-rating")["class"][1]],
                "availability": item.select_one(".availability").text.strip(),
            })

        next_link = soup.select_one("li.next a")
        url = urljoin(url, next_link["href"]) if next_link else None
        time.sleep(0.5)  
    return books


def main():
    home = get_soup(BASE_URL)
    all_books = []

    for link in home.select(".side_categories ul li ul li a"):
        name = link.text.strip()
        print("Scraping", name)
        all_books.extend(scrape_category(name, urljoin(BASE_URL, link["href"])))

    df = pd.DataFrame(all_books)
    df.to_csv("books.csv", index=False)
    print("Saved", len(df), "books to books.csv")


if __name__ == "__main__":
    main()