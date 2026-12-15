import re
import requests
from bs4 import BeautifulSoup
import pprint
import json

url = 'https://www.volgograd.kp.ru/'

response = requests.get(url)
response.encoding = 'utf-8'

soup = BeautifulSoup(response.text, 'html.parser')

# print(response.status_code)
#
# print(soup.body)

try:
    with open('homework_parser_4.json', 'r', encoding= 'utf-8') as f:
        data = json.load(f)
        pprint.pprint(data)
except:
    data = {}
    news_parser = {}

    news_main = soup.body
    news_a_main = soup.find_all('a', href = '/online/')
    for news_a_main in news_a_main[:1]:
        text = news_a_main.text
        href = news_a_main.get('href')
        domain = f'{url}{href}'
        print(domain)
        response = requests.get(domain)
        soup = BeautifulSoup(response.text, 'html.parser')
        news_div = soup.find_all('div', class_ = 'sc-1tputnk-0 bbyOTY')
        for new_div in news_div:
            new = new_div.get_text()
            news_parser[new] = ''
        data[text] = news_parser
        pprint.pprint(data)
        print(20*'+')
    with open('homework_parser_4.json', 'w', encoding= 'utf-8') as f:
        json.dump(data, f)




