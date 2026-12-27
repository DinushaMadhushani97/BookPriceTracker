📚 Book Price Tracker

A Python command-line application that scrapes book information, tracks prices, converts GBP to LKR using a live currency API, and manages book records. Supports CRUD operations, JSON storage, and CSV/TXT report generation using Object-Oriented Programming concepts.

✨ Features

Web Scraping: Collect book titles, prices, and availability from two website pages.

Currency Conversion: Convert GBP prices into LKR using a live exchange rate API.

Book Management: Add, view, search, update, and delete books.

Data Persistence: Save and load book records using JSON.

Summary Reports: Calculate total books, cheapest price, highest price, and average price.

Report Export: Export reports in CSV and TXT formats.

Error Handling: Handle invalid inputs, missing files, and network errors.

🛠️ Technologies Used

Python

Requests

BeautifulSoup

JSON

CSV

Object-Oriented Programming (OOP)

Exchange Rate API

📂 Project Structure

BookPriceTracker/
│
├── main.py
├── models.py
├── scraper.py
├── storage.py
│
├── data/
│   └── books.json
│
├── reports/
│   ├── report.csv
│   └── report.txt
│
├── requirements.txt
└── README.md

⚙️ Installation

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project directory

cd BookPriceTracker

3. Install the required dependencies

pip install -r requirements.txt

▶️ How to Run

Execute the following command:

python main.py

📋 Application Menu

1. Scrape Books from Website
2. View All Books
3. Search Book
4. Add New Book
5. Update Book
6. Delete Book
7. Convert Prices to LKR
8. Generate Summary Report
9. Export CSV Report
10. Export TXT Report
0. Exit

📊 Sample Report

BOOK PRICE TRACKER REPORT

Total Books: 40
Cheapest Book: Example Book (£10.50)
Most Expensive Book: Example Book (£55.99)
Average Price: £25.75

Sample values are for demonstration purposes.

🌐 External Resources

Book Scraping Website:
https://books.toscrape.com/

Currency Exchange Rate API:
https://open.er-api.com/v6/latest/GBP

🧩 OOP Concepts Implemented

Classes and Objects

Encapsulation

Inheritance

Polymorphism

Constructors (__init__)

Magic Methods (__str__, __len__, __eq__)

Custom Exceptions

👨‍💻 Author

Dinusha Premathilaka
