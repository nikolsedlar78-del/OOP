"""Задача 1.7 — клас Stack."""


class Stack:
    """Стек цілих чисел (LIFO).

    Методи:
        push(x): покласти ціле число нагору стека.
        pop(): зняти верхній елемент (None, якщо стек порожній).
        peek(): подивитися верхній елемент, не знімаючи (None, якщо порожній).
        size(): кількість елементів.
        is_empty(): чи порожній стек.
    """

    def __init__(self):
        self._items = []

    def push(self, x):
        """Кладе ціле число x нагору стека."""
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError("До стека можна додавати лише цілі числа")
        self._items.append(x)

    def pop(self):
        """Знімає і повертає верхній елемент; None, якщо стек порожній."""
        if not self._items:
            return None
        return self._items.pop()

    def peek(self):
        """Повертає верхній елемент без видалення; None, якщо стек порожній."""
        if not self._items:
            return None
        return self._items[-1]

    def size(self):
        """Повертає кількість елементів у стеку."""
        return len(self._items)

    def is_empty(self):
        """Повертає True, якщо стек порожній."""
        return not self._items

    def __repr__(self):
        return f"Stack({self._items})"
