"""Задача 1.10 — клас Library."""

from .book import Book


class Library:
    """Бібліотека — колекція об'єктів Book (із задачі 1.4).

    Методи:
        add(book): додати книгу.
        find(author): список книг заданого автора (без урахування регістру).
        total_pages(): сумарна кількість сторінок усіх книг.
        longest(): найдовша книга (None, якщо бібліотека порожня).
    """

    def __init__(self):
        self.books = []

    def add(self, book):
        """Додає книгу до бібліотеки."""
        if not isinstance(book, Book):
            raise TypeError("До бібліотеки можна додавати лише об'єкти Book")
        self.books.append(book)

    def find(self, author):
        """Повертає список книг автора (регістр не враховується)."""
        if not isinstance(author, str):
            raise TypeError("author має бути рядком")
        wanted = author.strip().casefold()
        return [b for b in self.books if b.author.strip().casefold() == wanted]

    def total_pages(self):
        """Повертає сумарну кількість сторінок усіх книг."""
        return sum(b.pages for b in self.books)

    def longest(self):
        """Повертає книгу з найбільшою кількістю сторінок або None."""
        if not self.books:
            return None
        return max(self.books, key=lambda b: b.pages)

    def __len__(self):
        return len(self.books)

    def __repr__(self):
        return f"Library(книг: {len(self.books)})"
