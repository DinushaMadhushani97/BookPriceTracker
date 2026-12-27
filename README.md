📚 Book Price Tracker

<div align="center">

<img src="Book Price Tracker Dashboard.png" alt="Book Price Tracker" width="100%">

<h2>Book Price Tracker</h2>

<p>A Python OOP Project for Web Scraping, Price Tracking and Currency Conversion</p>

<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Requests-HTTP-orange" alt="Requests">
<img src="https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-green" alt="BeautifulSoup">
<img src="https://img.shields.io/badge/Storage-JSON-purple" alt="JSON">

<p><strong>Scrape • Track • Convert • Manage • Report</strong></p>

</div>

📖 About the Project

Book Price Tracker is a Python command-line application that collects book information from an online bookstore, tracks prices, converts GBP to LKR using a live currency API, and manages book records.

The application provides an interactive menu to manage books, store information, and generate reports using Object-Oriented Programming concepts.

✨ Key Features

<table>
<tr>
<td width="50%" valign="top">

🌐 Web Scraping

Collect book titles, prices, and availability from multiple website pages.

</td>
<td width="50%" valign="top">

💱 Currency Conversion

Convert GBP prices into LKR using a live exchange rate API.

</td>
</tr>
<tr>
<td width="50%" valign="top">

📚 Book Management

Add, view, search, update, and delete book records.

</td>
<td width="50%" valign="top">

💾 Data Persistence

Save and load book information using JSON.

</td>
</tr>
<tr>
<td width="50%" valign="top">

📊 Summary Reports

Calculate total books, cheapest price, highest price, and average price.

</td>
<td width="50%" valign="top">

📄 Report Export

Generate and export reports in CSV and TXT formats.

</td>
</tr>
</table>

🛠️ Technologies Used

<table width="100%">
<thead>
<tr>
<th align="left" width="35%">Technology</th>
<th align="left">Purpose</th>
</tr>
</thead>
<tbody>
<tr><td><strong>Python</strong></td><td>Core programming language</td></tr>
<tr><td><strong>Requests</strong></td><td>HTTP requests and API integration</td></tr>
<tr><td><strong>BeautifulSoup</strong></td><td>Web scraping</td></tr>
<tr><td><strong>JSON</strong></td><td>Data storage</td></tr>
<tr><td><strong>CSV</strong></td><td>Report generation</td></tr>
<tr><td><strong>Object-Oriented Programming</strong></td><td>Application architecture</td></tr>
<tr><td><strong>Exchange Rate API</strong></td><td>Currency conversion</td></tr>
</tbody>
</table>

📂 Project Structure

<table>
<thead>
<tr>
<th align="left">File / Folder</th>
<th align="left">Description</th>
</tr>
</thead>
<tbody>
<tr><td><code>main.py</code></td><td>Application entry point and menu-driven interface</td></tr>
<tr><td><code>models.py</code></td><td>Book, Inventory, Exporter, CSVExporter and TextExporter classes</td></tr>
<tr><td><code>scraper.py</code></td><td>BookScraper and CurrencyConverter classes</td></tr>
<tr><td><code>storage.py</code></td><td>JSON data storage and loading</td></tr>
<tr><td><code>data/</code></td><td>Stores book records in JSON format</td></tr>
<tr><td><code>reports/</code></td><td>Stores exported CSV and TXT reports</td></tr>
<tr><td><code>requirements.txt</code></td><td>Project dependencies</td></tr>
<tr><td><code>README.md</code></td><td>Project documentation</td></tr>
</tbody>
</table>

⚙️ Installation & Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project directory

cd BookPriceTracker

3. Install dependencies

pip install -r requirements.txt

▶️ Run the Application

Execute the following command:

python main.py

📋 Application Menu

<table width="100%">
<thead>
<tr>
<th align="left" width="15%">Option</th>
<th align="left">Action</th>
</tr>
</thead>
<tbody>
<tr><td><strong>1</strong></td><td>Scrape Books from Website</td></tr>
<tr><td><strong>2</strong></td><td>View All Books</td></tr>
<tr><td><strong>3</strong></td><td>Search Book</td></tr>
<tr><td><strong>4</strong></td><td>Add New Book</td></tr>
<tr><td><strong>5</strong></td><td>Update Book</td></tr>
<tr><td><strong>6</strong></td><td>Delete Book</td></tr>
<tr><td><strong>7</strong></td><td>Convert Prices to LKR</td></tr>
<tr><td><strong>8</strong></td><td>Generate Summary Report</td></tr>
<tr><td><strong>9</strong></td><td>Export CSV Report</td></tr>
<tr><td><strong>10</strong></td><td>Export TXT Report</td></tr>
<tr><td><strong>0</strong></td><td>Exit Application</td></tr>
</tbody>
</table>

📊 Sample Summary Report

<table width="100%">
<thead>
<tr>
<th align="left">Report Metric</th>
<th align="left">Value</th>
</tr>
</thead>
<tbody>
<tr><td>Total Books</td><td><strong>40</strong></td></tr>
<tr><td>Cheapest Book</td><td>Example Book (£10.50)</td></tr>
<tr><td>Most Expensive Book</td><td>Example Book (£55.99)</td></tr>
<tr><td>Average Price</td><td><strong>£25.75</strong></td></tr>
</tbody>
</table>

<p><em>Sample values are for demonstration purposes.</em></p>

🧩 Object-Oriented Programming Concepts

<table>
<thead>
<tr>
<th align="left">Concept</th>
<th align="left">Implementation</th>
</tr>
</thead>
<tbody>
<tr><td>Classes and Objects</td><td>Book, Inventory, BookScraper and other classes</td></tr>
<tr><td>Encapsulation</td><td>Private attributes and property-based price validation</td></tr>
<tr><td>Inheritance</td><td>CSVExporter and TextExporter inherit from Exporter</td></tr>
<tr><td>Polymorphism</td><td>CSVExporter and TextExporter override the export() method</td></tr>
<tr><td>Constructors</td><td>__init__() method</td></tr>
<tr><td>Magic Methods</td><td>__str__(), __len__() and __eq__()</td></tr>
<tr><td>Custom Exceptions</td><td>InvalidBookPriceError</td></tr>
</tbody>
</table>

🌐 External Resources

Book Scraping Website: Books to Scrape

Currency Exchange API: Exchange Rate API

👨‍💻 Author

<div align="center">

Dinusha Premathilaka

Developed with ❤️ using Python

Book Price Tracker | Python OOP Project

</div>

<div align="center">
<sub>Thank you for visiting this repository! ⭐</sub>
</div>
