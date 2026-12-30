# Book Price Tracker - run this file
from models import Item, TrackerError
from scraper import Scraper, get_rate
from storage import CsvExporter, TextExporter, load_data, save_data


# Print books with numbers, in GBP and (if we have a rate) LKR
def show(items, rate):
    if len(items) == 0:
        print("No books found")
    number = 1
    for item in items:
        if rate:
            print(f"{number}. {item} | LKR {item.price * rate:,.2f}")
        else:
            print(f"{number}. {item}")
        number += 1


# Let the user search, then pick one book by its number
def find_book(inventory, rate):
    results = inventory.search(input("Search word: "))
    show(results, rate)
    if len(results) == 0:
        raise TrackerError("Try another word")
    number = input("Book number: ")
    if not number.isdecimal() or not 1 <= int(number) <= len(results):
        raise TrackerError("Invalid number")
    return results[int(number) - 1]


def main():
    try:
        inventory = load_data()
    except TrackerError as error:
        print(error)
        return

    try:
        rate = get_rate()
    except TrackerError as error:
        print(error)
        rate = None                 # show GBP only

    while True:
        print("\n1.Scrape 2.View 3.Search 4.Add 5.Update 6.Delete 7.Report 0.Exit")
        try:
            choice = input("Choose: ")
            if choice == "1":
                count = 0
                for book in Scraper().scrape():
                    if inventory.find(book.title) is None:
                        inventory.add(book)
                        count += 1
                print(f"Added {count} books")
            elif choice == "2":
                show(inventory.items, rate)
            elif choice == "3":
                show(inventory.search(input("Search key word: ")), rate)
            elif choice == "4":
                title = input("Title: ")
                price = input("Price (GBP): ")
                inventory.add(Item(title, price, "In stock"))
                print("Added")
            elif choice == "5": 
                book = find_book(inventory, rate)
                print("Press Enter to keep the old value")
                price = input("New price (GBP): ")
                if price:
                    book.price = price
                stock = input("Availability: ")
                if stock:
                    book.availability = stock
                print("Updated")
            elif choice == "6":
                inventory.items.remove(find_book(inventory, rate))
                print("Deleted")
            elif choice == "7":
                for exporter in [CsvExporter(), TextExporter()]:
                    exporter.export(inventory, rate)
                print("Saved report.csv and report.txt")
            elif choice == "0":
                break
            else:
                print("Invalid choice, Chooese from given items")
        except TrackerError as error:
            print("Error:", error)
        except OSError:
            print("Error: Could not write the file. Close it and try again.")
        except (KeyboardInterrupt, EOFError):
            break

    try:
        save_data(inventory)
        print("Data saved. Bye!")
    except OSError:
        print("Error: Could not save books.json")


main()