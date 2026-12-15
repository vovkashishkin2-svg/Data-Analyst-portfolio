import json
import requests
import csv
import random
# Параметры поиска вакансии, вводит пользователь
param_text = input("Вакансия: ").strip()
param_schedule = input("График (remote, fullDay или пусто): ").strip()
param_employment = input("Занятость (full, part или пусто): ").strip()

search_params = {'text': param_text}
if param_schedule: search_params['schedule'] = param_schedule
if param_employment: search_params['employment'] = param_employment

class API:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": ''
        })
    # Получаем все вакансии по нашим параметрам и получаем готовый список
    def get_all(self, params):
        try:
            response = self.session.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            return [{
                "Название": item.get('name', 'Без названия'),
                "График": item.get('schedule', 'Не указан'),
                "Занятость": item.get('employment', 'Не указана'),
                "url": item.get('alternate_url', 'Ссылка отсутствует')
            } for item in data.get('items', [])]
        except requests.exceptions.RequestException as e:
            print(f"Ошибка: {e}")
            return []
    # Получаем случайную вакансию из найденных
    def get_one(self, vacancies_list):
        return random.choice(vacancies_list) if vacancies_list else None

if __name__ == '__main__':
    hh_api = API('https://api.hh.ru/vacancies/')
    all_vacancies = hh_api.get_all(search_params)

    if all_vacancies:
        print(f"Найдено: {len(all_vacancies)}")
        print("Случайная:", hh_api.get_one(all_vacancies)['Название'])
        # Сохраняем найденные вакансии в текст
        with open('vacancies.json', 'w', encoding='utf-8') as f:
            json.dump(all_vacancies, f, ensure_ascii=False, indent=4)
        # Сохраняем найденные вакансии в таблицу
        with open('vacancies.csv', 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=all_vacancies[0].keys())
            writer.writeheader()
            writer.writerows(all_vacancies)
        print("Сохранено в vacancies.json и vacancies.csv")
    else:
        print("Ничего не найдено или доступ заблокирован.")