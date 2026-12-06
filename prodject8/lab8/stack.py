"""Задача 8.6: Stack через делегування (без успадкування від list)."""


class Stack:
    """Стек, що ВОЛОДІЄ списком і делегує йому роботу.

    Зв'язок: КОМПОЗИЦІЯ зі списком. Не успадковує list, тому методи
    append/insert/sort недоступні.
    """

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self):
        return len(self._items)

    def is_empty(self):
        return not self._items
