import requests
from send_email import send_email

api_key = "edef4d7ce2d74d5ebc699f0c6ab901db"
url = ("https://newsapi.org/v2/everything?"
       "q=tesla&"
       "from=2025-12-04&sortBy=publishedAt&"
       "apiKey=edef4d7ce2d74d5ebc699f0c6ab901db&"
       "language=en")

# Make a request to API
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and descriptions
body = ""
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = (body + article["title"] + "\n"
                + (article["description"] or "<There is no description for this article>") + "\n"
                + (article["url"] or "") + 2*"\n")

body = body.encode("utf-8")
send_email(message=body)
