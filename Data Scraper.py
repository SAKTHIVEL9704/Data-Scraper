import requests
from bs4 import BeautifulSoup
import csv


url = "http://quotes.toscrape.com/"


page = requests.get(url)


soup = BeautifulSoup(page.text, "html.parser")


quotes = soup.find_all("div", class_="quote")

with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author"])  

    for q in quotes:
        text = q.find("span", class_="text").get_text()
        author = q.find("small", class_="author").get_text()
        writer.writerow([text, author])

print(" Data saved to quotes.csv")
