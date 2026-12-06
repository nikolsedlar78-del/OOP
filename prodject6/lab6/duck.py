"""Задача 6.3: duck typing. Duck, Robot, Person не мають спільного предка."""
from .validation import require_str


class Duck:
    """Качка."""

    def quote(self):
        return "Quack!"


class Robot:
    """Робот із назвою моделі."""

    def __init__(self, model):
        self.model = require_str(model, "model")

    def quote(self):
        return f"{self.model}: Beep boop"


class Person:
    """Людина з ім'ям."""

    def __init__(self, name):
        self.name = require_str(name, "name")

    def quote(self):
        return f"{self.name}: Hello!"


def chorus(objs):
    """Збирає цитати об'єктів, що мають викликуваний quote(); решту пропускає."""
    quotes = []
    for obj in objs:
        quote = getattr(obj, "quote", None)
        if callable(quote):
            quotes.append(quote())
    return quotes
