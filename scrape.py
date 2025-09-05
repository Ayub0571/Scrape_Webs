import requests
from bs4 import BeautifulSoup

url = 'https://quotes.toscrape.com/'
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

quotes = soup.find_all('div', class_='quote')
for item in quotes:
    text = item.find('span', class_='text').text
    author = item.find('small', class_='author').text
    print(f"{text} — {author}")