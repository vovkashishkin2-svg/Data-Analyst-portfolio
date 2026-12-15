import json
import pprint
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

url = 'https://www.volgograd.kp.ru/'

response = requests.get(url, timeout=10)
response.encoding = 'utf-8'
soup = BeautifulSoup(response.text, 'html.parser')

try:
    with open('homework_parser_4.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        pprint.pprint(data)
except (FileNotFoundError, json.JSONDecodeError):
    data = {}

links = soup.find_all('a', href='/online/')
for link in links[:1]:
    text = link.text.strip()
    domain = urljoin(url, link.get('href'))
    print(domain)

    response = requests.get(domain, timeout=10)
    soup = BeautifulSoup(response.text, 'html.parser')

    news_parser = {}
    news_div = soup.find_all('div', class_='sc-1tputnk-0 bbyOTY')
    for new_div in news_div:
        new = new_div.get_text(strip=True)
        news_parser[new] = ''
    data[text] = news_parser
    pprint.pprint(data)
    print(20 * '+')

with open('homework_parser_4.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)



