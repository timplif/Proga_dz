class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}"


class Ebook(Book):
    def __init__(self, title, author, year, format):
        super().__init__(title, author, year)
        self.format = format

    def info(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}, Формат: {self.format}"


book = Book("Война и мир", "Лев Толстой", 1869)
ebook = Ebook("Война и мир", "Лев Толстой", 1869, "PDF")

print(book.info())
print(ebook.info())
