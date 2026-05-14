import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

books = soup.find_all(
    "article",
    class_="product_pod"
)

book_list = []

for book in books:

    name = book.find(
        "h3"
    ).find("a")["title"]

    price = book.find(
        "p",
        class_="price_color"
    ).text.strip()

    availability = book.find(
        "p",
        class_="instock availability"
    ).text.strip()

    rating = book.find(
        "p",
        class_="star-rating"
    )["class"][1]

    book_list.append([
        name,
        price,
        availability,
        rating
    ])

df = pd.DataFrame(
    book_list,
    columns=[
        "Book Name",
        "Price",
        "Availability",
        "Rating"
    ]
)

print(df)

df.to_csv(
    "books_reviews.csv",
    index=False
)