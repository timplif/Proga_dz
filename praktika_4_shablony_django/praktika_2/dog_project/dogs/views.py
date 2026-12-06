"""
Практика #2. Работа с Dog API (https://dog.ceo/dog-api/) через Django.

Функционал:
- функция GET-запросом возвращает список всех пород собак (нумерованный список);
- ввод нескольких пород через запятую (например: african, chow, dingo);
- функция запрашивает изображения введённых пород и выводит их на странице.
"""

import requests

from django.shortcuts import render

DOG_API_URL = 'https://dog.ceo/api'


def get_breeds_list():
    """GET-запрос: возвращает список всех пород собак."""
    response = requests.get(f'{DOG_API_URL}/breeds/list/all')
    response.raise_for_status()
    data = response.json()
    return list(data['message'].keys())


def get_breed_image(breed):
    """GET-запрос: возвращает ссылку на случайное фото породы или None."""
    response = requests.get(f'{DOG_API_URL}/breed/{breed}/images/random')
    if response.status_code != 200:
        return None
    return response.json()['message']


def index(request):
    """Главная страница: список пород + фото введённых пород."""
    breeds = get_breeds_list()

    entered = []
    images = []
    not_found = []
    breeds_input = request.GET.get('breeds', '').strip()

    if breeds_input:
        entered = [b.strip().lower() for b in breeds_input.split(',') if b.strip()]
        for breed in entered:
            image_url = get_breed_image(breed)
            if image_url:
                images.append({'breed': breed, 'url': image_url})
            else:
                not_found.append(breed)

    context = {
        'breeds': breeds,
        'breeds_input': breeds_input,
        'images': images,
        'not_found': not_found,
    }
    return render(request, 'dogs/index.html', context)
