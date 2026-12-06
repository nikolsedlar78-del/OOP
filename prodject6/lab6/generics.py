"""Задача 6.8: параметричний поліморфізм: largest і TypedList."""
from collections.abc import MutableSequence


def largest(items, key=None):
    """Найбільший елемент (за key, якщо задано). Потрібен лише оператор <.

    При рівності повертає перший; ValueError для порожньої колекції.
    """
    items = list(items)
    if not items:
        raise ValueError("largest() of empty collection")
    keyf = key if key is not None else (lambda x: x)
    best = items[0]
    for item in items[1:]:
        if keyf(best) < keyf(item):
            best = item
    return best


class Score:
    """Власний клас, що підтримує лише порівняння через __lt__."""

    def __init__(self, points):
        self.points = points

    def __lt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented
        return self.points < other.points

    def __eq__(self, other):
        return isinstance(other, Score) and self.points == other.points

    def __hash__(self):
        return hash(self.points)

    def __repr__(self):
        return f"Score({self.points!r})"


class TypedList(MutableSequence):
    """Список, що приймає лише елементи заданого типу (isinstance, TypeError інакше)."""

    def __init__(self, item_type, iterable=()):
        if not isinstance(item_type, type):
            raise TypeError("item_type must be a type")
        self.item_type = item_type
        self._items = []
        self.extend(iterable)

    def _check(self, value):
        if not isinstance(value, self.item_type):
            raise TypeError(
                f"expected {self.item_type.__name__}, got {type(value).__name__}"
            )
        return value

    def __getitem__(self, index):
        return self._items[index]

    def __setitem__(self, index, value):
        if isinstance(index, slice):
            self._items[index] = [self._check(v) for v in value]
        else:
            self._items[index] = self._check(value)

    def __delitem__(self, index):
        del self._items[index]

    def __len__(self):
        return len(self._items)

    def insert(self, index, value):
        self._items.insert(index, self._check(value))

    def __repr__(self):
        return f"TypedList({self.item_type.__name__}, {self._items!r})"
