from datetime import datetime


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}"

    def __str__(self):
        return f"'{self.title}' — {self.author} ({self.year})"

    def __eq__(self, other):
        return (self.title == other.title and
                self.author == other.author and
                self.year == other.year)

    @property
    def age(self):
        return datetime.now().year - self.year

    @age.setter
    def age(self, value):
        self.year = datetime.now().year - value

    @classmethod
    def from_string(cls, text):
        title, author, year = text.split(", ")
        return cls(title, author, int(year))


book1 = Book("Война и мир", "Лев Толстой", 1869)
book2 = Book("Война и мир", "Лев Толстой", 1869)
book3 = Book.from_string("Мастер и Маргарита, Михаил Булгаков, 1967")

print(book1)
print(book1 == book2)
print(book1 == book3)

print(f"Возраст книги: {book1.age} лет")

book3.age = 60
print(f"Новый год издания book3: {book3.year}")
