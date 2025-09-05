import requests
from bs4 import BeautifulSoup

url = 'https://quotes.toscrape.com/author/Albert-Einstein/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

words = soup('div', class_='author-details')
with open('data/einstein.txt', 'w', encoding='utf-8') as file:
    for i in words:
        name = i.find('h3', class_='author-title').text
        born = i.find('span', class_= 'author-born-date').text
        city = i.find('span', class_='author-born-location').text
        file.write(f'{name} - {born} - {city}')


# counter = 0
# for  q, i in enumerate(words, start=1):
#     text = i.find('span', class_='text').text
#     author = i.find('small', class_='author').text
#     if 'love' in text:
#         counter += 1
#         print(f'{q}. {text} - {author} - {counter}')
#
# with open('data/quote_s.txt', 'w', encoding='utf-8') as file:
#     counter = 0
#     for i, q in enumerate(words, start=1):
#         text = q.find('span', class_='text').text
#         author = q.find('small', class_='author').text
#         if author == 'Albert Einstein':
#             file.write(f'{i}. {text} - {author}\n')

# import csv
# with open('data/quote_s.txt', 'w', encoding='utf-8', newline='') as file_csv:
#     writer = csv.writer(file_csv)
#     writer.writerow(['Context', 'Author'])
#
#     for i in words:
#         text = i.find('span', class_='text').text.strip()
#         author = i.find('small', class_='author').text.strip()
#         writer.writerow([f'{text} - {author}'])




# with open('data/quote_s.txt', 'w', encoding='utf-8') as file:
#     for i, q in enumerate(words, start=1):
#         text = q.find('span', class_='text').text
#         author = q.find('small', class_='author').text
#         file.write(f'{i}. {text} - {author}\n')

# import csv
# with open('data/test_2.csv', 'w', encoding='utf-8', newline='') as file_csv:
#     writer = csv.writer(file_csv)
#     writer.writerow(['Context', 'Author'])
#
#
#     count = 1
#     for page in range(1, 4):  # Pages 1 to 3
#         url = f'https://quotes.toscrape.com/page/{page}/'
#         response = requests.get(url)
#         soup = BeautifulSoup(response.text, 'html.parser')
#         quotes = soup.find_all('div', class_='quote')
#
#     for q in quotes:
#         text = q.find('span', class_='text').text.strip()
#         author = q.find('small', class_='author').text.strip()
#         writer.writerow([count, text, author])
#         count += 1

