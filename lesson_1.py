import requests
from bs4 import BeautifulSoup

# url = 'https://quotes.toscrape.com'
# response = requests.get(url)
# soup = BeautifulSoup(response.text, 'html.parser')
#
# quotes = soup.find_all('div', class_='quote')  # all quotes
#
# for i, q in enumerate(quotes[:5], start=1):  # just 5
#     text = q.find('span', class_='text').text
#     author = q.find('small', class_='author').text
#     print(f'{i}. {text} — {author}')

# url = 'https://quotes.toscrape.com/author/Albert-Einstein/'
# response = requests.get(url)
# soup = BeautifulSoup(response.text, 'html.parser')
#
# author_info  = soup.find('div', class_='author-details')  # all quotes
# name = author_info.find('h3', class_='author-title').text.strip()
# birth_data = author_info.find('span', class_='author-born-date').text.strip()
# birth_place = author_info.find('span', class_= 'author-born-location').text.strip()
# bio = author_info.find('div', class_='author-description').text.strip()
# print(f'{name}')
# print(f'born: {birth_data} - {birth_place}')
# print(f'{bio}')

url = 'https://quotes.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

quotes  = soup.find_all('div', class_='quote')
for i in quotes:
    text = i.find('span', class_='text').text
    author = i.find('small', class_='author').text
    if author == 'Albert Einstein':
        print(f'{text} - {author}')

# count = 0
# for i in quotes:
#     if i.find('small', class_='author').text == 'Albert Einstein':
#         count += 1
# print(count)

# with open('data/quotes.txt', 'w', encoding='utf-8') as file:
#     for i in quotes:
#         author = i.find('small', class_='author').text
#         text = i.find('span', class_='text').text
#         file.write(f'{text} - {author}')


# authors = set()
# for i in quotes:
#     authors.add(i.find('small', class_='author').text)
# print(sorted(authors))

# for i in quotes:
#     text = i.find('span',  class_='text').text
#     if 'life' in text.lower():
#         print(text)