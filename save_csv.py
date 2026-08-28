import requests
import csv
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')
quote_elements = soup.find_all('div', class_='quote')

with open('quotes.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Quote', 'Author'])
    
    for item in quote_elements:
        quote = item.find('span', class_='text').text
        author = item.find('small', class_='author').text
        writer.writerow([quote, author])

print("ডাটা সফলভাবে quotes.csv ফাইলে সেভ হয়েছে!")
