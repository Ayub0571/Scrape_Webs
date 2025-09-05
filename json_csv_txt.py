#Json
# JSON json.dump()	dict, list - for writing
# json.load() - for reading
# json.dump(quotes_data, f, indent=4, ensure_ascii=False)

#CSV
# Task	                            Use
# Write rows manually	        csv.writer(file)
# Read rows as lists	        csv.reader(file)
# Read rows as dictionaries	    csv.DictReader(file)
# newline='' is needed on Windows to prevent empty lines
# reader = csv.DictReader(file)

# import json
#
# data = {"name": "Alice", "age": 30, "is_admin": True}
# with open('data/bio.json', 'w', encoding='utf-8') as f:
#     json.dump(data, f, indent=4)
#
# with open('data/bio.json', 'r', encoding='utf-8') as f:
#     data = json.load(f)
# print(data)

import csv
# with open('data/test_ing.csv', 'w', encoding='utf-8', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['Name', 'Age', 'City'])
#     writer.writerow(['Alice', '30', 'London'])
#     writer.writerow(['Bob', '35', 'Parice'])
#
# with open('data/test_ing.csv', 'r', encoding='utf-8') as file:
#     reader = csv.reader(file)
#     for i in reader:
#         print(i)

import requests
from bs4 import BeautifulSoup

url = 'https://quotes.toscrape.com'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

quote = soup.find_all('div', class_='quote')

with open('data/test_ing.csv', 'w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Text', 'Author'])

    for  q,i in enumerate(quote, start=1) :
        text = i.find('span', class_='text').text.strip()
        author = i.find('small', class_='author').text.strip()
        writer.writerow([f'{q}. {text} - {author}'])

import json
json_data = []
for i in quote:
    text = i.find('span', class_='text').text.strip()
    author = i.find('small', class_='author').text.strip()

    data_js = {

        'author': author,
        'text': text,
    }
    if 'love' in text:
        json_data.append(data_js)
with open('data/test.json', 'w', encoding='utf-8') as file:
    json.dump(json_data, file, indent=4, ensure_ascii=False)


with open('data/quotes.txt', 'w', encoding='utf-8') as file:
    for  q,i in enumerate(quote):
        text = i.find('span', class_='text').text.strip()
        author = i.find('small', class_='author').text.strip()
        if 'Jane Austen' == author:
            file.write(f'{q}. {text}', author)



