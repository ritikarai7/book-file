# Book File Scraper

A Python-based web scraping project that extracts book and product information from websites and stores the data in CSV files for further analysis.

## Features

* Scrapes book details from web pages.
* Extracts product information from websites.
* Stores scraped data in CSV format.
* Uses Selenium for dynamic content handling.
* Uses BeautifulSoup for HTML parsing.

## Project Structure

```text
book-file/
│
├── book.py
├── books.csv
├── aethrone.py
├── aethrone_products.csv
├── products_section.csv
└── README.md
```

## Technologies Used

* Python
* Selenium
* BeautifulSoup4
* Requests
* CSV

## Installation

Clone the repository:

```bash
git clone https://github.com/ritikarai7/book-file.git
cd book-file
```

Install dependencies:

```bash
pip install requests beautifulsoup4 selenium
```

## Usage

Run the book scraper:

```bash
python book.py
```

Run the product scraper:

```bash
python aethrone.py
```

## Output

The scraped data is exported into CSV files:

* books.csv
* aethrone_products.csv
* products_section.csv

## Learning Outcomes

This project demonstrates:

* Web Scraping with Python
* HTML Parsing using BeautifulSoup
* Browser Automation using Selenium
* Data Extraction and Storage
* CSV File Handling

## Author

Ritika Rai

GitHub: https://github.com/ritikarai7
