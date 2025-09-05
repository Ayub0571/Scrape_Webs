from xml.etree.ElementTree import indent

import requests
from bs4 import BeautifulSoup
import os


# page = 1
#
#
# with open('data/quotes.txt', 'w', encoding='utf-8') as file:
#     while True:
#         url = f'https://quotes.toscrape.com/page/{page}/'
#         response = requests.get(url)
#         soup = BeautifulSoup(response.text, 'html.parser')
#
#         quote = soup.find_all('div', class_='quote')
#         if not quote:
#             break
#         for q,i in enumerate(quote, start=1) :
#             text = i.find('span', class_='text').text.strip()
#             author = i.find('small', class_='author').text.strip()
#             file.write(f'{q}. {text} - {author}\n')
#         page += 1


# page = 1
# os.makedirs('data/authors', exist_ok=True)
#
# while True:
#     url = f'https://quotes.toscrape.com/page/{page}/'
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
#
#     quote = soup.find_all('div', class_='quote')
#     if not quote:
#         break
#     for i in quote:
#         text = i.find('span', class_='text').text
#         author = i.find('small', class_='author').text
#
#         filename = f'data/authors/{author.replace(' ', '_')}.txt'
#
#
#         with open(filename, 'a', encoding='utf-8') as f:
#             f.write(f'{text}\n')
#     page += 1

import requests
from bs4 import BeautifulSoup
import os

# page = 1
# quote_count = 0
#
# os.makedirs('data/authors', exist_ok=True)
#
# while True:
#     url = f'https://quotes.toscrape.com/page/{page}/'
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
#
#     quotes = soup.find_all('div', class_='quote')
#     if not quotes:
#         break
#
#     for i in quotes:
#         text = i.find('span', class_='text').text.strip()
#         author = i.find('small', class_='author').text.strip()
#
#         if author == 'Albert Einstein':
#             quote_count += 1
#             filename = f"data/authors/{author.replace(' ', '_')}.txt"
#
#             with open(filename, 'a', encoding='utf-8') as f:
#                 f.write(f'{quote_count}. {text}\n')
#
#     page += 1

# with open('data/bio.txt', 'w', encoding='utf-8') as f:
#     url = 'https://quotes.toscrape.com/author/Jane-Austen/'
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
#
#     quotes = soup.find_all('div', class_='author-details')
#
#     for i in quotes:
#         name = i.find('h3', class_='author-title').text.strip()
#         born_data = i.find('span', class_='author-born-date').text.strip()
#         born_place = i.find('span', class_='author-born-location').text.strip()
#         bio = i.find('div', class_='author-description').text.strip()
#         f.write(f'{name}\n{born_data}\n{born_place}\n{bio}')

# import json
# url = 'https://quotes.toscrape.com'
# response = requests.get(url)
# soup = BeautifulSoup(response.text, 'html.parser')
#
# quotes = soup.find_all('div', class_='quote')
#
# quote_data = []
# for i in quotes:
#     text = i.find('span', class_='text').text
#     author = i.find('small', class_='author').text
#     quote_data.append({
#         'author': author,
#         'text': text
#     })
#
# with open('data/bio.json', 'w', encoding='utf-8') as file:
#     json.dump(quote_data, file, indent=4, ensure_ascii=False)

import requests
from bs4 import BeautifulSoup
import json

bio_url = 'https://quotes.toscrape.com/author/Jane-Austen/'
quotes_url = 'https://quotes.toscrape.com/'

# 1. Get Author Info
response = requests.get(bio_url)
soup = BeautifulSoup(response.text, 'html.parser')
info = soup.find('div', class_='author-details')

name = info.find('h3', class_='author-title').text.strip()
born_data = info.find('span', class_='author-born-date').text.strip()
born_place = info.find('span', class_='author-born-location').text.strip()
bio = info.find('div', class_='author-description').text.strip()

# 2. Get All Quotes
response_2 = requests.get(quotes_url)
soup2 = BeautifulSoup(response_2.text, 'html.parser')
quotes_html = soup2.find_all('div', class_='quote')

# 3. Filter Quotes by This Author
quotes = []
for q in quotes_html:
    author = q.find('small', class_='author').text.strip()
    if author == name:
        text = q.find('span', class_='text').text.strip()
        quotes.append(text)

# 4. Combine All Into One Dict
q_data = {
    'name': name,
    'date': born_data,
    'place': born_place,
    'bio': bio,
    'quotes': quotes
}

# 5. Save to JSON
with open('data/bio.json', 'w', encoding='utf-8') as file:
    json.dump(q_data, file, indent=4, ensure_ascii=False)

