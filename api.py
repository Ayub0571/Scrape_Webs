# import requests
# import json
#
# url = 'https://ru.wikipedia.org/w/api.php'
#
# # Parameters for the API request
# params = {
#     'action': 'query',
#     'format': 'json',
#     'titles': 'Джордан, Майкл',  # Michael Jordan in Russian
#     'prop': 'extracts',
#     'exintro': True,
#     'explaintext': True,
# }
#
# try:
#     response = requests.get(url, params=params)
#     response.raise_for_status()  # Raises an error for bad status codes
#     data = response.json()
#
#     # Extract the page content
#     pages = data['query']['pages']
#     for page_id in pages:
#         print(pages[page_id]['extract'])
#
# except requests.exceptions.RequestException as e:
#     print(f"Error fetching data: {e}")
#
# url = "https://catfact.ninja/fact" # returns a random quote
# response = requests.get(url)
# if response.status_code == 200:
#     data = response.json()
#     print(data['fact'])
# else:
#     print(response.status_code)



# res = requests.get(url)
# if res.status_code == 200:
#     data = res.json()
#     print("🐱 Cat fact:", data['fact'])
# else:
#     print("Error:", res.status_code)# see what it returns

# facts = []
# url = "https://catfact.ninja/fact" # returns a random quote
# for i in range(5):
#     response = requests.get(url)
#     data = response.json()
#     if response.status_code == 200:
#         facts.append({
#             "id": i + 1,
#             "fact": data['fact']
#         })
#
#
#
# with open('data/fact_cats.json', 'w', encoding='utf-8') as file:
#     json.dump(facts, file, indent=4, ensure_ascii=False)
# fact = []
# url = 'https://catfact.ninja/facts?limit=5'
# parmas = {'limit': 5}
#
# resp = requests.get(url, params=parmas)
# if resp.status_code == 200:
#     data = resp.json()
#     for i, n in enumerate(data['data'], start=1):
#         fact.append({
#             'id':i,
#             'fact': n['fact']
#         })
#     with open('data/fact_cats.json', 'w', encoding='utf-8') as file:
#         json.dump(fact, file, indent=4, ensure_ascii=False)
# else:
#      print("Request failed:", resp.status_code)
