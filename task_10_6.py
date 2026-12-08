"""Задача 10.6: завжди відсортована колекція."""
from bisect import bisect_left, insort


class SortedList:
    """Список, що завжди залишається відсортованим."""

    def __init__(self, iterable=()):
        self._data = sorted(iterable)

    def add(self, value):
        """Додає елемент на правильну позицію (O(log n) пошук)."""
        insort(self._data, value)

    def remove(self, value):
        """Видаляє елемент; ValueError, якщо його немає."""
        i = bisect_left(self._data, value)
        if i == len(self._data) or self._data[i] != value:
            raise ValueError(f"{value!r} немає в SortedList")
        del self._data[i]

    def __contains__(self, value):
        """Перевірка належності двійковим пошуком."""
        i = bisect_left(self._data, value)
        return i < len(self._data) and self._data[i] == value

    def __len__(self):
        return len(self._data)

    def __getitem__(self, index):
        """Індекс або зріз (зріз повертає SortedList)."""
        if isinstance(index, slice):
            result = SortedList()
            result._data = self._data[index]
            return result
        return self._data[index]

    def __iter__(self):
        return iter(self._data)

    def __repr__(self):
        return f"SortedList({self._data!r})"
