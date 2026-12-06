"""Задача 5.8: ReprMixin, EqMixin; Point, Book."""
from .validation import require_str, require_number, require_int


class ReprMixin:
    """Автоматичний __repr__ за атрибутами екземпляра."""

    def __repr__(self):
        attrs = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({attrs})"


class EqMixin:
    """__eq__ за атрибутами; об'єкти різних класів не рівні.

    __hash__ узгоджено з __eq__ (об'єкти слід вважати незмінними).
    """

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return vars(self) == vars(other)

    def __hash__(self):
        return hash((type(self).__name__, *vars(self).values()))


class Point(ReprMixin, EqMixin):
    """Точка на площині."""

    def __init__(self, x, y):
        super().__init__()
        self.x = require_number(x, "x")
        self.y = require_number(y, "y")


class Book(ReprMixin, EqMixin):
    """Книга: назва, автор, рік."""

    def __init__(self, title, author, year):
        super().__init__()
        self.title = require_str(title, "title")
        self.author = require_str(author, "author")
        self.year = require_int(year, "year", minimum=0)
