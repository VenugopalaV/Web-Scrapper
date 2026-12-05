import requests
from bs4 import BeautifulSoup
import csv
from lxml import etree
from lxml import html


entry = f'http://customer-{username}:{password}@pr.oxylabs.io:7777'

proxies = {
    'http': entry,
    'https': entry,
}
# Get html content upon request
def data_request(url):

    # Send a Get request to a website
    #response = requests.get(url,proxies=proxies)

    # Send a Get request to a website without proxy
    response = requests.get(url)

    #Check if the request was successfull
    if response.status_code != 200:
        print(f"Request Failed with {response.status_code}")
        return None
    return  response

#Parse the HTML content with BeautifulSoup
def data_scrapper(html_content):

    soup = BeautifulSoup(html_content, "html.parser")
    #Extract all the books listed from the page
    books = soup.find_all("article",class_="product_pod")

    details = {}
    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        details[title] = price
    return details

def data_scraper_xpath(html_content):
    
    tree = html.fromstring(html_content)
    #book_title = tree.xpath('//article[@class="product_pod"]/h3/a/@title')
    articles = tree.xpath('//article[@class="product_pod"]')

    for a in articles:
        title = a.xpath('.//h3/a/text()')
        price = a.xpath('.//div[@class="product_price"]/p/text()')
        print(title, price)

def save_data(details ,file_name):
    with open (file_name,"w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price"])
        for title, price in details.items():
            writer.writerow([title,price])
            #print(detail)
        
def main():

    # SandBox website to scrape required information
    url = "https://books.toscrape.com/"

    while len(argv) != 2 or 
        print (f"Currect usage is {__name__} base url of books.toscrape website")

    url = "https://books.toscrape.com/"

    response = data_request(url)

    if response is None:
        return 0
    
    details = data_scraper_xpath(response.content)
    #print(book_title)
    #save_data(details,"data/book_details.csv")
    

if __name__ == "__main__":
    main()

