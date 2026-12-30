# Book Data Web Scraper

Task 1 (Web Scraping) of my Data Analytics internship at CodeAlpha.

The script collects book details from [books.toscrape.com](https://books.toscrape.com/), a website made for practising web scraping, and saves them to a CSV file.

## Data collected

| Column | Meaning |
|---|---|
| title | Name of the book |
| category | Category it is listed under |
| price | Price in pounds (£) |
| rating | Star rating from 1 to 5 |
| availability | Stock status |

## Tools used

Python, Requests, BeautifulSoup and pandas.

## How to run

```
pip install -r requirements.txt
python scraper.py
```

The output is saved as `books.csv` in the folder you run it from.

## How it works

1. Reads the category links from the home page.
2. Opens each category and picks out the details of every book.
3. Follows the "next" button until the category has no more pages.
4. Waits half a second between pages to avoid overloading the site.
5. Saves everything to a CSV file using pandas.

## Note

This is a practice site and its prices and ratings are randomly assigned, so the data does not reflect the real book market.
