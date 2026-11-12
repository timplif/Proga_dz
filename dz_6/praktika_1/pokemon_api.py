"""
Практика #1. Работа с PokéAPI (https://pokeapi.co/).

Программа:
1. GET-запросом на endpoint /pokemon получает список первых 20 покемонов.
2. Извлекает имена покемонов и выводит их списком.
3. Через input() запрашивает имя покемона.
4. GET-запросом получает полную информацию о выбранном покемоне.
5. Выводит имя, тип, вес, рост и способности.
"""

import requests

BASE_URL = 'https://pokeapi.co/api/v2'


def get_pokemon_list():
    """Отправляет GET-запрос на /pokemon и возвращает имена первых 20 покемонов."""
    response = requests.get(f'{BASE_URL}/pokemon', params={'limit': 20})
    response.raise_for_status()
    data = response.json()
    return [pokemon['name'] for pokemon in data['results']]


def get_pokemon_info(name):
    """Отправляет GET-запрос и возвращает подробную информацию о покемоне."""
    response = requests.get(f'{BASE_URL}/pokemon/{name.lower()}')
    response.raise_for_status()
    return response.json()


def print_pokemon_info(info):
    """Извлекает и выводит данные о покемоне."""
    types = ', '.join(t['type']['name'] for t in info['types'])
    abilities = ', '.join(a['ability']['name'] for a in info['abilities'])

    print('\n=== Информация о покемоне ===')
    print(f"Имя: {info['name']}")
    print(f"Тип: {types}")
    print(f"Вес: {info['weight']}")
    print(f"Рост: {info['height']}")
    print(f"Способности: {abilities}")


def main():
    # 1-2. Список первых 20 покемонов
    names = get_pokemon_list()
    print('Список первых 20 покемонов:')
    for i, name in enumerate(names, start=1):
        print(f'{i}. {name}')

    # 3. Ввод имени покемона
    name = input('\nИмя покемона: ').strip().lower()

    # 4-5. Запрос и вывод подробной информации
    try:
        info = get_pokemon_info(name)
        print_pokemon_info(info)
    except requests.exceptions.HTTPError:
        print(f'Покемон с именем "{name}" не найден.')


if __name__ == '__main__':
    main()
