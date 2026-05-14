import requests
import pandas as pd

url = "https://store.steampowered.com/appreviews/730?json=1"

response = requests.get(url)

data = response.json()

reviews = data["reviews"]

review_list = []

for review in reviews:

    customer_name = review["author"]["steamid"]

    review_text = review["review"]

    rating = (
        "Positive"
        if review["voted_up"]
        else "Negative"
    )

    votes = review["votes_up"]

    comments = review["comment_count"]

    review_list.append([
        customer_name,
        review_text,
        rating,
        votes,
        comments
    ])

df = pd.DataFrame(
    review_list,
    columns=[
        "Customer",
        "Review",
        "Rating",
        "Votes",
        "Comments"
    ]
)

print(df)

df.to_csv(
    "steam_reviews.csv",
    index=False
)