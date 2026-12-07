# Datheon Data Engineering Internship

This repository contains two beginner-friendly Python projects.

## Task 1: Web Scraper (`web_scraper.py`)

Scrapes book data (title, price, rating, availability, link) from
https://books.toscrape.com, a practice website made for scraping.
It follows the "next" button through the pages and saves the data to
`books.csv` and `books.json`.

By default it scrapes 10 pages (200 books). Change `max_pages` in the
script to scrape more or fewer pages (the site has 50 pages).

## Task 2: Data Cleaning (`data_cleaning.py`)

Reads `books.csv` with Pandas, inspects it, handles missing values,
removes duplicates, fixes formats, cleans column names, converts data
types, and saves `books_cleaned.csv`.

## How to run

1. Install Python 3 from https://www.python.org
2. Open a terminal in this folder.
3. Install the libraries:

```
pip install -r requirements.txt
```

4. Run Task 1 first:

```
python web_scraper.py
```

5. Then run Task 2:

```
python data_cleaning.py
```

## Files

| File | Purpose |
|------|---------|
| web_scraper.py | Task 1 code |
| data_cleaning.py | Task 2 code |
| requirements.txt | Libraries to install |
| books.csv, books.json | Created by Task 1 |
| books_cleaned.csv | Created by Task 2 |
