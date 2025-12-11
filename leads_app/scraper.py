import requests
from bs4 import BeautifulSoup


def scrape_google_maps(query):
    url = f"https://www.google.com/maps/search/{query.replace(' ', '+')}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, 'html.parser')


    leads = []
    for place in soup.select("div.qBF1Pd"):
        name = place.text.strip()


        leads.append({
            "name": name,
            "phone": "",
            "email": "",
            "website": "",
            "source": "googlemaps"
        })

    return leads
    

def scrape_ecommerce(url):
    headers = {'User-Agent': 'Mozilla/5.0'}
    r =  requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, 'html.parser')

    leads = []
    


    for item in soup.select(".product"):
        leads.append({
            "name": item.select_one(".product-title").text.strip(),
            "phone": "",
            "email": "",
            "website": url,
            "source": "ecommerce",
        })

    return leads

# this is just for testing the scraper
url = "http://books.toscrape.com/"
r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")

leads = []
for book in soup.select(".product_pod"):
    title = book.h3.a.attrs['title']
    price = book.select_one(".price_color").text
    leads.append({"name": title, "price": price})

print(leads)