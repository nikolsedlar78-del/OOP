"""Задача 8.3: Library, Book, Reader."""
from .validation import require_str


class Book:
    """Книга. Існує незалежно від бібліотеки й читача."""

    def __init__(self, title, author):
        self.title = require_str(title, "title")
        self.author = require_str(author, "author")

    def __repr__(self):
        return f"Book({self.title!r})"


class Library:
    """Бібліотека, що зберігає посилання на книги.

    Зв'язок: АГРЕГАЦІЯ з Book. Книги створюються ззовні й переживають бібліотеку;
    сама бібліотека лише тримає на них посилання.
    """

    def __init__(self, name, books=()):
        self.name = require_str(name, "name")
        self._books = []
        for book in books:
            self.add(book)

    def add(self, book):
        """Додає книгу (TypeError для не-Book, ValueError, якщо вона вже тут)."""
        if not isinstance(book, Book):
            raise TypeError("only Book instances can be added")
        if any(b is book for b in self._books):
            raise ValueError("this book is already in the library")
        self._books.append(book)

    def has(self, title):
        return any(b.title == title for b in self._books)

    def take(self, title):
        """Видає (прибирає з бібліотеки) книгу за назвою; KeyError, якщо немає."""
        for i, book in enumerate(self._books):
            if book.title == title:
                return self._books.pop(i)
        raise KeyError(title)

    def books(self):
        """Книги, що зараз у бібліотеці (кортеж)."""
        return tuple(self._books)

    def __len__(self):
        return len(self._books)


class Reader:
    """Читач, що тимчасово тримає позичені книги.

    Зв'язок: АГРЕГАЦІЯ з Book (книги належать бібліотеці й повертаються їй).
    """

    def __init__(self, name):
        self.name = require_str(name, "name")
        self._books = []

    def borrow(self, library, title):
        """Переносить книгу з бібліотеки до читача."""
        if not isinstance(library, Library):
            raise TypeError("library must be a Library")
        book = library.take(title)
        self._books.append(book)
        return book

    def give_back(self, library, title):
        """Повертає книгу до бібліотеки; KeyError, якщо в читача її немає."""
        if not isinstance(library, Library):
            raise TypeError("library must be a Library")
        for i, book in enumerate(self._books):
            if book.title == title:
                library.add(self._books.pop(i))
                return
        raise KeyError(title)

    def books(self):
        return tuple(self._books)
