import json
import requests
from bs4 import BeautifulSoup
from pymongo import MongoClient


BASE_URL = "https://quotes.toscrape.com"

quotes = []
authors = {}

url = BASE_URL

while url:

    response = requests.get(url)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")

    quote_blocks = soup.find_all("div", class_="quote")

    for quote in quote_blocks:

        text = quote.find("span", class_="text").text

        author = quote.find("small", class_="author").text

        tags = [
            tag.text
            for tag in quote.find_all("a", class_="tag")
        ]

        quotes.append({
            "tags": tags,
            "author": author,
            "quote": text
        })

        if author not in authors:

            author_link = quote.find("a")["href"]

            author_page = requests.get(
                BASE_URL + author_link
            )

            author_soup = BeautifulSoup(
                author_page.text,
                "html.parser"
            )

            fullname = author_soup.find(
                "h3",
                class_="author-title"
            ).text.strip()

            born_date = author_soup.find(
                "span",
                class_="author-born-date"
            ).text.strip()

            born_location = author_soup.find(
                "span",
                class_="author-born-location"
            ).text.strip()

            description = author_soup.find(
                "div",
                class_="author-description"
            ).text.strip()

            authors[author] = {
                "fullname": fullname,
                "born_date": born_date,
                "born_location": born_location,
                "description": description
            }

    next_page = soup.find("li", class_="next")

    if next_page:
        url = BASE_URL + next_page.a["href"]
    else:
        url = None


with open(
        "quotes.json",
        "w",
        encoding="utf-8"
) as file:

    json.dump(
        quotes,
        file,
        ensure_ascii=False,
        indent=4
    )


with open(
        "authors.json",
        "w",
        encoding="utf-8"
) as file:

    json.dump(
        list(authors.values()),
        file,
        ensure_ascii=False,
        indent=4
    )


print("JSON файли створено")


# ==========================
# MongoDB Atlas
# ==========================

MONGO_URI = "YOUR_MONGODB_ATLAS_URI"

client = MongoClient(MONGO_URI)

db = client["quotes_db"]

authors_collection = db["authors"]
quotes_collection = db["quotes"]

authors_collection.delete_many({})
quotes_collection.delete_many({})

with open(
        "authors.json",
        "r",
        encoding="utf-8"
) as file:

    authors_data = json.load(file)

authors_collection.insert_many(authors_data)

with open(
        "quotes.json",
        "r",
        encoding="utf-8"
) as file:

    quotes_data = json.load(file)

quotes_collection.insert_many(quotes_data)

print("Дані успішно завантажені в MongoDB Atlas")