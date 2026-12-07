import csv
import json
import time

import requests
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com/catalogue/"
url = base_url + "page-1.html"
max_pages = 10

books = []
page_number = 1

while url is not None and page_number <= max_pages:
    print("Scraping page", page_number)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        break

    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.find_all("article", class_="product_pod")

    for item in items:
        title_tag = item.select_one("h3 a")
        price_tag = item.select_one("p.price_color")
        rating_tag = item.select_one("p.star-rating")
        stock_tag = item.select_one("p.availability")

        if title_tag is not None:
            title = title_tag.get("title", "")
            link = base_url + title_tag.get("href", "")
        else:
            title = ""
            link = ""

        if price_tag is not None:
            price = price_tag.text.strip()
        else:
            price = ""

        if rating_tag is not None and len(rating_tag.get("class", [])) > 1:
            rating = rating_tag.get("class")[1]
        else:
            rating = ""

        if stock_tag is not None:
            availability = stock_tag.text.strip()
        else:
            availability = ""

        book = {
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
            "link": link,
        }
        books.append(book)

    next_tag = soup.select_one("li.next a")
    if next_tag is not None:
        url = base_url + next_tag.get("href", "")
    else:
        url = None

    page_number = page_number + 1
    time.sleep(1)

print("Total books collected:", len(books))

if len(books) == 0:
    print("No data collected. Files were not created.")
else:
    with open("books.csv", "w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=books[0].keys())
        writer.writeheader()
        writer.writerows(books)

    with open("books.json", "w", encoding="utf-8") as json_file:
        json.dump(books, json_file, indent=4, ensure_ascii=False)

    print("Saved books.csv and books.json")
