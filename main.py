import requests
query = "What type of food have sugar on it?"
api = "a0371b07f74142eaa8bf6e8dac3edb5b"
url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&apiKey={api}"
print(url)
r = requests.get(url)

data = r.json()
print(data)
articles = data["articles"]


for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"])
    print("\n***********************************\n")