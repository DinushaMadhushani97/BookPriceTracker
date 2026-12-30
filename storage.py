# Saving, loading and reports
import csv
import json

from models import Inventory, Item, TrackerError


def save_data(inventory):
    data = []
    for item in inventory.items:
        data.append({"title": item.title, "price": item.price,
                     "availability": item.availability})
    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_data():
    inventory = Inventory()
    try:
        with open("books.json", encoding="utf-8") as f:
            for book in json.load(f):
                inventory.add(Item(book["title"], book["price"],
                                   book["availability"]))
    except FileNotFoundError:
        print("No saved file yet. Starting empty.")
    except (ValueError, KeyError, TypeError):
        raise TrackerError("books.json is damaged. Fix or delete it.")
    return inventory

# Inheritance and polymorphism
class Exporter:                     # base class
    def export(self, inventory, rate):
        if len(inventory) == 0:
            raise TrackerError("No books to report")
        cheapest = inventory.items[0]
        expensive = inventory.items[0]
        total = 0
        for item in inventory.items:
            if item.price < cheapest.price:
                cheapest = item
            if item.price > expensive.price:
                expensive = item
            total += item.price
        rows = [
            ["Total items", len(inventory)],
            ["Cheapest", str(cheapest)],
            ["Most expensive", str(expensive)],
            ["Average price (GBP)", round(total / len(inventory), 2)],
        ]
        if rate:                    # add LKR values when we have a rate
            rows.append(["Cheapest (LKR)", round(cheapest.price * rate, 2)])
            rows.append(["Most expensive (LKR)", round(expensive.price * rate, 2)])
            rows.append(["Average price (LKR)", round(total / len(inventory) * rate, 2)])
        self.write(rows)

    def write(self, rows):
        pass                        # child classes override this


class CsvExporter(Exporter):
    def write(self, rows):
        with open("report.csv", "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)


class TextExporter(Exporter):
    def write(self, rows):
        with open("report.txt", "w", encoding="utf-8") as f:
            for row in rows:
                f.write(f"{row[0]}: {row[1]}\n")