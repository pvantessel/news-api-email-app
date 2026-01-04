import requests
from send_email import send_email
from datetime import date

# Define params
base_url = "https://newsapi.org/v2/everything?"
topic = "Apple"
sort_by = "publishedAt"
language = "en"
api_key = "edef4d7ce2d74d5ebc699f0c6ab901db"
today = date.today().strftime("%d-%m-%Y")

url = (
    f"{base_url}"
    f"q={topic}&"
    f"sortBy={sort_by}&"
    f"language={language}&"
    f"apiKey={api_key}"
)

# API request
request = requests.get(url)
content = request.json()

# Build email body
body = ""

for article in content["articles"][:20]:
    title = article.get("title") or ""
    description = article.get("description") or "No description available."
    link = article.get("url") or ""

    body += f"{title}\n{description}\n{link}\n\n"

# Form subject
subject = f"News overview {today}"

# Send email
send_email(subject=subject, body=body)
