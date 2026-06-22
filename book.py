import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://books.toscrape.com/"

data = []
count = 0

url = base_url + "catalogue/page-1.html"

while True:
    print(f"\nScraping Page: {url}")

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text.strip()

        rating = book.find("p")["class"][1]

        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        product_url = (
            base_url + "catalogue/" +
            book.h3.a["href"].replace("../../../", "")
        )

        # Visit product page to get category
        product_response = requests.get(product_url)
        product_soup = BeautifulSoup(product_response.text, "html.parser")

        breadcrumbs = product_soup.find(
            "ul", class_="breadcrumb"
        ).find_all("li")

        category = breadcrumbs[2].text.strip()

        count += 1

        # Print book details
        print(f"\nBook #{count}")
        print(f"Title        : {title}")
        print(f"Price        : {price}")
        print(f"Rating       : {rating}")
        print(f"Availability : {availability}")
        print(f"Category     : {category}")
        print(f"Product URL  : {product_url}")
        print("-" * 80)

        data.append([
            title,
            price,
            rating,
            availability,
            category,
            product_url
        ])

    next_button = soup.find("li", class_="next")

    if next_button:
        page_num = int(url.split("page-")[-1].split(".")[0]) + 1
        url = base_url + f"catalogue/page-{page_num}.html"
    else:
        break

with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Book Title",
        "Price",
        "Rating",
        "Availability",
        "Category",
        "Product Page URL"
    ])

    writer.writerows(data)

print("\n" + "=" * 80)
print(f"Total Books Scraped: {len(data)}")
print("CSV file successfully created: books.csv")
print("=" * 80)