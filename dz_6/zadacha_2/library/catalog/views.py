from django.shortcuts import render

# Временные данные о книгах (вместо БД — модели будут позже)
BOOKS = [
    {
        'id': 1,
        'title': 'Мастер и Маргарита',
        'author': 'Михаил Булгаков',
        'description': 'Роман о визите дьявола в Москву 1930-х годов.',
        'year': 1967,
        'genre': 'Роман',
        'available': True,
    },
    {
        'id': 2,
        'title': 'Евгений Онегин',
        'author': 'Александр Пушкин',
        'description': 'Роман в стихах о любви и судьбе молодого дворянина.',
        'year': 1833,
        'genre': 'Роман в стихах',
        'available': False,
    },
    {
        'id': 3,
        'title': 'Преступление и наказание',
        'author': 'Фёдор Достоевский',
        'description': 'История студента Раскольникова и его теории о праве на убийство.',
        'year': 1866,
        'genre': 'Психологический роман',
        'available': True,
    },
]


def book_list(request):
    """Список всех книг каталога."""
    context = {'books': BOOKS}
    return render(request, 'catalog/book_list.html', context)


def book_detail(request, book_id):
    """Подробная информация о книге по её id."""
    book = None
    for item in BOOKS:
        if item['id'] == book_id:
            book = item
            break
    context = {'book': book}
    return render(request, 'catalog/book_detail.html', context)
