import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')
quotes = soup.find_all('span', class_='text')

print("--- প্রথম ৫টি উক্তি ---")
for i, quote in enumerate(quotes[:5], 1):
    print(f"{i}. {quote.text}")
