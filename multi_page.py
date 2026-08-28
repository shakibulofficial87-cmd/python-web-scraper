import requests
import csv
from bs4 import BeautifulSoup

with open('all_quotes.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Quote', 'Author'])

    for page in range(1, 4):
        url = f"http://quotes.toscrape.com/page/{page}/"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        for item in soup.find_all('div', class_='quote'):
            quote = item.find('span', class_='text').text
            author = item.find('small', class_='author').text
            writer.writerow([quote, author])

print("৩টি পেজের সব ডাটা all_quotes.csv ফাইলে সেভ হয়েছে!")
