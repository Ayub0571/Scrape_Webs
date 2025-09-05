import requests
import json
import csv


# url = 'https://catfact.ninja/facts?limit=5'
# response = requests.get(url)
# print(response.status_code)
# data = response.json()
# print(data)
# for i in data['data']:
#     print('-' ,i['fact'])
#
# with open('data/test_cats.json', 'w', encoding='utf-8') as file:
#     json.dump(data, file, indent=4)

# for q,i in enumerate(data, start=1):
#     print( f'{q}. {i}' )


# url = 'https://catfact.ninja/facts'
# params = {'limit': 20}
#
# response = requests.get(url, params=params)
#
# data = response.json()
#
# long_facts = []
#
# for i in data['data']:
#     if len(i['fact']) > 100:
#         long_facts.append({'fact': i['fact']})
#
# with open('data/longer_facts.json', 'w', encoding='utf-8') as file:
#     json.dump(long_facts, file, indent=4, ensure_ascii=False)

# url = 'https://catfact.ninja/facts?limit=5'
# params = {'limit': 10}
#
# response = requests.get(url, params=params)
# data= response.json()
# with open('data/fact_cats.txt', 'w', encoding='utf-8') as files:
#     filter_cat = []
#     for i in data['data']:
#         fact = i['fact']
#         if len(fact) > 80:
#             filter_cat.append({'fact': fact})
#             files.write(filter_cat)
#
# with open('data/cat_facts.json', 'w', encoding='utf-8') as file:
#     json.dump(filter_cat, file, indent=4, ensure_ascii=False)
#
# with open('data/test_2.csv.csv', 'w', encoding='utf-8', newline='') as f:
#     writer = csv.DictWriter(f, fieldnames=['fact'])
#     writer.writeheader()
#     for i in filter_cat:
#         writer.writerow(i)

import requests
import re

# Указываем страницу и параметры API
url = "https://ru.wikipedia.org/w/api.php"
params = {
    "action": "query",
    "titles": "Джордан, Майкл",
    "prop": "revisions",
    "rvprop": "content",
    "rvslots": "main",
    "format": "json"
}

resp = requests.get(url, params=params)
data = resp.json()

page = next(iter(data['query']['pages'].values()))
content = page['revisions'][0]['slots']['main']['*']

# Регулярки для инфобокса
patterns = {
    "Дата рождения": r"\|\s*родился\s*=\s*(.+)",
    "Рост": r"\|\s*рост\s*=\s*([\d]+ см)",
    "Вес": r"\|\s*вес\s*=\s*([\d]+ кг)"
}

info = {}
for key, pat in patterns.items():
    match = re.search(pat, content)
    info[key] = match.group(1).strip() if match else None

print(info)
