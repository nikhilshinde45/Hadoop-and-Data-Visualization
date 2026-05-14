import pandas as pd
import requests

url = "https://store.steampowered.com/appreviews/730?json=1"
response = requests.get(url)
data = response.json()

reviews = data["reviews"]
review_list = []

for review in reviews:
  customername = review["author"]["steamid"]
  review_text = review["review"]
  rating = (
    "Positive"
    if(review["voted_up"]) else
    "Negative"
  )
  votes = review["votes_up"]
  comments = review["comment_count"]
  review_list.append([
    customername,
    review_text,
    rating,
    votes,
    comments
    
    
    
    
  ])
  
  
  
df = pd.DataFrame(
  review_list,
  columns=[
    "customer Name",
    "Review",
    "Ratings",
    "Votes",
    "Comments"
    
  ]
)

print(df)

df.to_csv(
  "review.csv",
  index=False
)