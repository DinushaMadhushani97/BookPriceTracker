# Getting data from the internet
import requests
from bs4 import BeautifulSoup

from models import Item, TrackerError


def get_page(url):
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        raise TrackerError("Network problem. Check your internet.")
    if response.status_code != 200:
        raise TrackerError(f"Website error: {response.status_code}")
    return response


class Scraper:
    def scrape(self):
        books = []
        for page in range(1, 3):        # pages 1 and 2
            url = f"https://books.toscrape.com/catalogue/page-{page}.html"
            soup = BeautifulSoup(get_page(url).content, "html.parser")
            for box in soup.find_all("article"):
                title = box.h3.a["title"]
                price = box.find(class_="price_color").text.replace("£", "")
                stock = box.find(class_="availability").text.strip()
                books.append(Item(title, price, stock))
        return books


def get_rate():
    response = get_page("https://open.er-api.com/v6/latest/GBP")
    try:
        return response.json()["rates"]["LKR"]
    except (ValueError, KeyError):
        raise TrackerError("Could not read the exchange rate")