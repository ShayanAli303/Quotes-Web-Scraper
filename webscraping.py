import requests
from bs4 import BeautifulSoup
import pandas as pd

base = "http://quotes.toscrape.com/page/{}/"
data = []
page = 1
while True:
    url = base.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")
    if not quotes:
        break
    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]

        data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags)
        })
    page += 1
df = pd.DataFrame(data)
df.to_csv("quotes_data.csv", index=False)
print("Scraped all pages")