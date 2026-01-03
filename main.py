import requests

api_key = "edef4d7ce2d74d5ebc699f0c6ab901db"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2025-12-03&sortBy=publishedAt&"
       "apiKey=edef4d7ce2d74d5ebc699f0c6ab901db")

# Make a request to API
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and descriptions
for article in content["articles"]:
    print(article["title"])
    print(article["description"])

