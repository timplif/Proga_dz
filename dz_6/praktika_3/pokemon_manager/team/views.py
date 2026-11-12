"""
Практика #3. Менеджер команды Pokémon (https://pokeapi.co/).

Возможности:
- добавление покемона в команду (если его там ещё нет);
- удаление покемона из команды;
- просмотр подробной информации обо всех покемонах команды;
- поиск покемона по имени;
- тренировочный бой между двумя покемонами команды.

Команда хранится в сессии пользователя.
"""

import requests

from django.shortcuts import render, redirect

POKE_API_URL = 'https://pokeapi.co/api/v2'


def fetch_pokemon(name):
    """GET-запросом получает данные покемона по имени. Возвращает dict или None."""
    response = requests.get(f'{POKE_API_URL}/pokemon/{name.lower().strip()}')
    if response.status_code != 200:
        return None
    data = response.json()

    stats = {stat['stat']['name']: stat['base_stat'] for stat in data['stats']}
    return {
        'name': data['name'],
        'types': [t['type']['name'] for t in data['types']],
        'weight': data['weight'],
        'height': data['height'],
        'abilities': [a['ability']['name'] for a in data['abilities']],
        'sprite': data['sprites']['front_default'],
        'stats': stats,
        'total_stats': sum(stats.values()),
    }


def get_team(request):
    """Возвращает список имён покемонов в команде пользователя."""
    return request.session.get('team', [])


def index(request):
    """Главная страница: команда, формы добавления, поиска и боя."""
    team = get_team(request)
    team_info = [fetch_pokemon(name) for name in team]

    context = {
        'team': team_info,
        'search_name': request.GET.get('search', '').strip(),
        'message': request.GET.get('message', ''),
    }
    return render(request, 'team/index.html', context)


def add_pokemon(request):
    """Добавляет покемона в команду, если его там ещё нет."""
    if request.method != 'POST':
        return redirect('index')

    name = request.POST.get('name', '').strip().lower()
    team = get_team(request)
    pokemon = fetch_pokemon(name)

    if pokemon is None:
        message = f'Покемон "{name}" не найден в PokéAPI.'
    elif name in team:
        message = f'{pokemon["name"]} уже есть в команде!'
    else:
        team.append(name)
        request.session['team'] = team
        message = f'{pokemon["name"]} добавлен в команду!'

    return redirect(f'/?message={message}')


def remove_pokemon(request, name):
    """Удаляет покемона из команды."""
    team = get_team(request)
    if name in team:
        team.remove(name)
        request.session['team'] = team
        message = f'{name} удалён из команды.'
    else:
        message = f'{name} не найден в команде.'

    return redirect(f'/?message={message}')


def search_pokemon(request):
    """Ищет покемона по имени и показывает подробную информацию."""
    name = request.GET.get('name', '').strip()
    pokemon = fetch_pokemon(name) if name else None

    context = {
        'name': name,
        'pokemon': pokemon,
        'not_found': name and pokemon is None,
    }
    return render(request, 'team/search.html', context)


def battle(request):
    """Тренировочный бой между двумя покемонами команды."""
    name_1 = request.GET.get('first', '').strip().lower()
    name_2 = request.GET.get('second', '').strip().lower()

    first = fetch_pokemon(name_1) if name_1 else None
    second = fetch_pokemon(name_2) if name_2 else None

    winner = None
    if first and second:
        if first['total_stats'] > second['total_stats']:
            winner = first['name']
        elif first['total_stats'] < second['total_stats']:
            winner = second['name']
        else:
            winner = 'Ничья'

    # Строки таблицы со сравнением характеристик
    stat_rows = []
    if first and second:
        for stat_name, value in first['stats'].items():
            stat_rows.append({
                'name': stat_name,
                'first': value,
                'second': second['stats'][stat_name],
            })

    context = {
        'first': first,
        'second': second,
        'winner': winner,
        'stat_rows': stat_rows,
        'first_name': name_1,
        'second_name': name_2,
    }
    return render(request, 'team/battle.html', context)
