import csv
import json
import random

import requests

HH_URL = 'https://api.hh.ru/vacancies'


class HHApi:
    """Мини-клиент к api.hh.ru: поиск вакансий по параметрам."""

    def __init__(self, base_url=HH_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'vacancy-parser/1.0'})

    def get_all(self, params):
        # per_page=100 — максимум, который hh отдаёт за один запрос
        params = {**params, 'per_page': 100}
        try:
            response = self.session.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            print(f'Ошибка запроса: {e}')
            return []

        result = []
        for item in data.get('items', []):
            result.append({
                'Название': item.get('name', 'Без названия'),
                # schedule и employment приходят объектами, достаём понятное имя
                'График': (item.get('schedule') or {}).get('name', 'Не указан'),
                'Занятость': (item.get('employment') or {}).get('name', 'Не указана'),
                'url': item.get('alternate_url', 'Ссылка отсутствует'),
            })
        return result

    def get_one(self, vacancies_list):
        # случайная вакансия из найденных
        return random.choice(vacancies_list) if vacancies_list else None


def ask_params():
    text = input('Вакансия: ').strip()
    schedule = input('График (remote, fullDay, Enter — пропустить): ').strip()
    employment = input('Занятость (full, part, Enter — пропустить): ').strip()
    params = {'text': text, 'schedule': schedule, 'employment': employment}
    # пустые ответы в запрос не отправляем
    return {k: v for k, v in params.items() if v}


def save(vacancies):
    with open('vacancies.json', 'w', encoding='utf-8') as f:
        json.dump(vacancies, f, ensure_ascii=False, indent=4)
    # utf-8-sig — чтобы excel открыл без кракозябр
    with open('vacancies.csv', 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=vacancies[0].keys())
        writer.writeheader()
        writer.writerows(vacancies)


def main():
    hh = HHApi()
    vacancies = hh.get_all(ask_params())
    if not vacancies:
        print('Ничего не найдено или доступ заблокирован.')
        return

    print(f'Найдено: {len(vacancies)}')
    print('Случайная:', hh.get_one(vacancies)['Название'])
    save(vacancies)
    print('Сохранено в vacancies.json и vacancies.csv')


if __name__ == '__main__':
    main()
