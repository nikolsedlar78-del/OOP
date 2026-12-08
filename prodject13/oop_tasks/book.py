"""Задача 1.4 — клас Book."""


class Book:
    """Книга з відстеженням прогресу читання.

    Атрибути:
        title (str): назва.
        author (str): автор.
        pages (int): загальна кількість сторінок (> 0).
        current_page (int): поточна сторінка (0..pages).

    Методи:
        read(n): прочитати n сторінок (не далі останньої).
        progress(): відсоток прочитаного (0..100).
        is_finished(): чи прочитана книга повністю.
    """

    def __init__(self, title, author, pages, current_page=0):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Автор має бути непорожнім рядком")
        if isinstance(pages, bool) or not isinstance(pages, int):
            raise TypeError("Кількість сторінок має бути цілим числом")
        if pages <= 0:
            raise ValueError("Кількість сторінок має бути більшою за нуль")
        if isinstance(current_page, bool) or not isinstance(current_page, int):
            raise TypeError("Поточна сторінка має бути цілим числом")
        if not 0 <= current_page <= pages:
            raise ValueError("Поточна сторінка має бути в межах 0..pages")
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = current_page

    def read(self, n):
        """Читає n сторінок, але не далі останньої.

        Повертає, скільки сторінок було прочитано фактично.
        """
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n має бути цілим числом")
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        actually_read = min(n, self.pages - self.current_page)
        self.current_page += actually_read
        return actually_read

    def progress(self):
        """Повертає відсоток прочитаного (від 0 до 100)."""
        return self.current_page / self.pages * 100

    def is_finished(self):
        """Повертає True, якщо прочитано всі сторінки."""
        return self.current_page == self.pages

    def __repr__(self):
        return (
            f"Book({self.title!r}, {self.author!r}, "
            f"{self.pages}, current_page={self.current_page})"
        )
