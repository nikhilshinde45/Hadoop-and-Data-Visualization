import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://webscraper.io/test-sites/e-commerce/static"

response = requests.get(url)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

products = soup.find_all(
    "div",
    class_="thumbnail"
)

product_list = []

for product in products:

    name = product.find(
        "a",
        class_="title"
    ).text.strip()

    price = product.find(
        "h4",
        class_="price"
    ).text.strip()

    description = product.find(
        "p",
        class_="description"
    ).text.strip()

    reviews = product.find(
        "p",
        class_="review-count"
    ).text.strip()

    rating = len(
        product.find_all(
            "span",
            class_="ws-icon ws-icon-star"
        )
    )

    product_list.append([
        name,
        price,
        description,
        reviews,
        rating
    ])

df = pd.DataFrame(
    product_list,
    columns=[
        "Product Name",
        "Price",
        "Description",
        "Reviews",
        "Rating"
    ]
)

print(df)

df.to_csv(
    "ecommerce_reviews.csv",
    index=False
)