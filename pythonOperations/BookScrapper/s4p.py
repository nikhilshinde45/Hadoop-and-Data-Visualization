import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
soul = BeautifulSoup(
  response.text,
  "html.parser"
)

books = soul.find_all(
   "article",
   class_="product_pod"
)

book_list = []

for book in books:
  name=book.find(
    "h3"
  ).find("a")["title"]
  price=book.find(
    "p",
    class_="price_color"
  ).text.strip()
  availability=book.find(
    "p",
    class_="instock availability"
  ).text.strip()
  rating=book.find(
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
  columns=
  [
    "Name Of Book",
    "Price Of Book",
    "Availability Of Book",
    "Rating Of Book"
  ]
)

print(df)

df.to_csv(
  "books.csv",
  index=False
)
  