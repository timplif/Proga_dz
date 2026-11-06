from abc import ABC, abstractmethod


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass


class Book(Printable):
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def print_info(self):
        print(f"Книга '{self.title}', автор {self.author}, год издания {self.year}")


book = Book("Война и мир", "Лев Толстой", 1869)
book.print_info()
