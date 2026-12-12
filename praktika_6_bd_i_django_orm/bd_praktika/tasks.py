import json
import os
import sqlite3

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from library.models import AvailableTable, Book, BookCopy, BookSelection

# Вариант по коду 23433: Толстой / 5 от А до Я / поэмы / в наличии / «хочу прочитать»

RESULTS_FILE = "results.sqlite3"


def main():
    # Разведка: какие таблицы видны под своим логином
    print("Доступные таблицы:")
    for t in AvailableTable.objects.order_by("table_schema", "table_name"):
        print("  {}.{}".format(t.table_schema, t.table_name))

    # Задание 1. Фильтрация: книги Толстого, ID и названия
    tolstoy = list(
        Book.objects.filter(author="Толстой").order_by("id").values("id", "title")
    )
    print("1. Книги Толстого:", tolstoy)

    # Задание 2. Сортировка: пять книг от А до Я, при равном названии по ID
    az = list(Book.objects.order_by("title", "id").values("id", "title")[:5])
    print("2. Пять книг от А до Я:", az)

    # Задание 3. Связь таблиц: поэмы с остатком, включая ноль
    poems = [
        {
            "id": copy.book_id,
            "title": copy.book.title,
            "available_copies": copy.available_copies,
        }
        for copy in BookCopy.objects.select_related("book")
        .filter(book__genre="поэма")
        .order_by("book_id")
    ]
    print("3. Поэмы (ID, название, остаток):", poems)

    # Задание 4. Подсчёт: книги в наличии (книги, не экземпляры)
    in_stock = BookCopy.objects.filter(available_copies__gt=0).count()
    print("4. Книг в наличии:", in_stock)

    # Задание 5. Подборка «хочу прочитать»: минимум три разные книги
    wanted = list(Book.objects.order_by("id").values("id", "title")[:3])
    wanted_ids = [b["id"] for b in wanted]
    for book_id in wanted_ids:
        BookSelection.objects.get_or_create(book_id=book_id)
    print("5. Хочу прочитать (записано в book_selection):", wanted)

    with open("task5.txt", "w", encoding="utf-8") as f:
        f.write(
            "-- Задание 5: добавить выбранные книги в свою book_selection\n"
            "INSERT INTO book_selection (book_id) VALUES\n"
            + ",\n".join("  ({})".format(i) for i in wanted_ids)
            + ";\n"
        )

    # Задание 3 (раздел 03): сохранить пять результатов в локальный SQLite
    results = {
        1: tolstoy,
        2: az,
        3: poems,
        4: in_stock,
        5: wanted_ids,
    }
    conn = sqlite3.connect(RESULTS_FILE)
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS results ("
            "task_no INTEGER PRIMARY KEY, result_json TEXT NOT NULL)"
        )
        for task_no, result in results.items():
            conn.execute(
                "INSERT OR REPLACE INTO results VALUES (?, ?)",
                (task_no, json.dumps(result, ensure_ascii=False)),
            )
        conn.commit()
        print("Сохранено в results.sqlite3:")
        for task_no, result_json in conn.execute(
            "SELECT task_no, result_json FROM results ORDER BY task_no"
        ):
            print("  пункт {}: {}".format(task_no, result_json))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
