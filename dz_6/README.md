# ДЗ 6 — Шаблоны Django (Лекция 4.1)

## Задача #2
Создан проект **library** и приложение **catalog**, выполнена базовая настройка:
регистрация приложения в `INSTALLED_APPS`, `TIME_ZONE`, `STATIC_URL`, `TEMPLATES`.

Путь: `zadacha_2/library/`

## Задача #3
В проекте library создан шаблон **book_detail.html** и view-функция
`book_detail(request, book_id)` для отображения информации о книге.
Дополнительно: список книг (`book_list.html`) и переход по `{% url %}`.

Путь: `zadacha_2/library/catalog/templates/catalog/book_detail.html`

## Практика #1 — PokéAPI
Скрипт `praktika_1/pokemon_api.py`:
- GET-запрос на endpoint `/pokemon` — список первых 20 покемонов;
- вывод имён списком;
- ввод имени покемона через `input()`;
- GET-запрос полной информации о покемоне: имя, тип, вес, рост, способности.

Запуск: `python3 praktika_1/pokemon_api.py`

## Практика #2 — Dog API на Django
Проект `praktika_2/dog_project/` (приложение **dogs**):
- функция GET-запросом получает список всех пород собак (нумерованный список);
- ввод нескольких пород через запятую (например: `african, chow, dingo`);
- функция запрашивает и выводит изображения введённых пород.

Запуск:
```
cd praktika_2/dog_project
python3 manage.py migrate
python3 manage.py runserver
```

## Практика #3 — Менеджер команды Pokémon
Проект `praktika_3/pokemon_manager/` (приложение **team**), PokéAPI:
- добавление покемонов в команду (если их там ещё нет);
- удаление покемонов из команды;
- подробная информация обо всех покемонах команды;
- поиск покемона по имени;
- тренировочный бой между двумя покемонами.

Команда хранится в сессии пользователя.

Запуск:
```
cd praktika_3/pokemon_manager
python3 manage.py migrate
python3 manage.py runserver
```

## Зависимости
- Python 3
- Django 5+
- requests (`pip install requests`)
