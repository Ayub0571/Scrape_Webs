# import requests
# from bs4 import BeautifulSoup
#
#
#
# url = 'https://quotes.toscrape.com/'
# response = requests.get(url)
# soup = BeautifulSoup(response.text, 'html.parser')
#
# html = soup.find_all('div', class_='quote')
# for i in html:
#     text = i.find('span', class_='text').text
#     if 'life' in text.lower():
#         print(text)



import requests
from bs4 import BeautifulSoup
import csv

url = 'https://quotes.toscrape.com/'
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')



# for i in htmls:
#     text = i.find('span', class_='text').text
#     if 'person' in text.lower():
#         print(text)


# for q, i in enumerate(htmls, start=1) :
#     text = i.find('span', class_='text').text
#     author = i.find('small', class_='author').text.strip()
#     if author == 'Albert Einstein':
#         print(f'{q}. {text} - {author}')

htmls = soup.find_all('div', class_='quote')
with open('data/test.csv', 'w', encoding='utf-8', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(['Quote', 'Author'])  # Header

    for i in htmls:
        text = i.find('span', class_='text').text.strip()
        author = i.find('small', class_='author').text.strip()
        if author == 'Albert Einstein':
            writer.writerow([f'{text} - {author}'])


with open('data/test.csv', 'r', encoding='utf-8') as csv_reader:
    cont = csv.reader(csv_reader)
    for i in cont:
        print(i)










