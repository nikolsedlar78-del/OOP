"""Задача 11.1: бібліотека (діаграма класів → код).

Діаграма в умові не відобразилась, тому прийнято стандартну модель:
Library "1" *-- "0..*" Loan (журнал належить бібліотеці — композиція),
Library o-- Book, Library o-- Reader, Loan --> Book, Loan --> Reader.
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional


class LibraryError(Exception):
    """Спільний базовий виняток бібліотеки."""


class BookNotFoundError(LibraryError):
    """Книги немає в бібліотеці (атрибут: isbn)."""

    def __init__(self, isbn):
        self.isbn = isbn
        super().__init__(f"книгу {isbn!r} не знайдено")


class BookAlreadyLentError(LibraryError):
    """Книга вже видана (атрибут: isbn)."""

    def __init__(self, isbn):
        self.isbn = isbn
        super().__init__(f"книга {isbn!r} уже видана")


class BookNotLentError(LibraryError):
    """Спроба повернути книгу, яка не була видана (атрибут: isbn)."""

    def __init__(self, isbn):
        self.isbn = isbn
        super().__init__(f"книга {isbn!r} не видана")


class ReaderNotRegisteredError(LibraryError):
    """Читача не зареєстровано (атрибут: reader_id)."""

    def __init__(self, reader_id):
        self.reader_id = reader_id
        super().__init__(f"читача {reader_id!r} не зареєстровано")


@dataclass(frozen=True)
class Book:
    """Книга."""

    isbn: str
    title: str
    author: str = ""


@dataclass(frozen=True)
class Reader:
    """Читач."""

    id: int
    name: str


@dataclass
class Loan:
    """Запис журналу позик."""

    book: Book
    reader: Reader
    loan_date: date
    return_date: Optional[date] = None

    @property
    def is_active(self):
        """True, поки книгу не повернули."""
        return self.return_date is None


class Library:
    """Бібліотека: каталог, читачі та журнал позик (Loan належить їй)."""

    def __init__(self):
        self._books = {}
        self._readers = {}
        self._loans = []

    def add_book(self, book):
        """Додає книгу до каталогу (дубль ISBN — ValueError)."""
        if book.isbn in self._books:
            raise ValueError(f"книга {book.isbn!r} уже є в каталозі")
        self._books[book.isbn] = book

    def register(self, reader):
        """Реєструє читача."""
        self._readers[reader.id] = reader

    def is_lent(self, isbn):
        """True, якщо є активна позика цієї книги."""
        return any(l.is_active and l.book.isbn == isbn for l in self._loans)

    def lend(self, isbn, reader_id, when=None):
        """Видає книгу читачу.

        Кидає BookNotFoundError, ReaderNotRegisteredError або
        BookAlreadyLentError.
        """
        if isbn not in self._books:
            raise BookNotFoundError(isbn)
        if reader_id not in self._readers:
            raise ReaderNotRegisteredError(reader_id)
        if self.is_lent(isbn):
            raise BookAlreadyLentError(isbn)
        loan = Loan(self._books[isbn], self._readers[reader_id], when or date.today())
        self._loans.append(loan)
        return loan

    def return_book(self, isbn, when=None):
        """Приймає книгу назад; BookNotLentError, якщо вона не видана."""
        for loan in self._loans:
            if loan.is_active and loan.book.isbn == isbn:
                loan.return_date = when or date.today()
                return loan
        raise BookNotLentError(isbn)

    @property
    def loans(self):
        """Журнал позик (копія, лише для читання)."""
        return tuple(self._loans)
