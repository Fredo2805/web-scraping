import requests
from bs4 import BeautifulSoup

# URL to scrape
url = 'https://www.telcel.com/personas/planes-de-renta/tarifas-y-opciones/telcel-libre'  # Replace with the actual URL you want to scrape

# Fetch the page
response = requests.get(url)

print(response)
# Check for successful response
if response.status_code == 200:
    # Parse the page content
    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.find_all('div', class_='tb-planes')
    for quote in quotes:
        print(quote.get_text(strip=True))
    print("PROCESO EXITOSO!")
else:
    print(f"Failed to retrieve page: {response.status_code}")
