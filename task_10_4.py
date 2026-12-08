"""Задача 10.4: ітератор і багаторазово ітерований клас."""


class Fibonacci:
    """Ітератор перших n чисел Фібоначчі (одноразовий — вичерпується)."""

    def __init__(self, n):
        if n < 0:
            raise ValueError("n має бути >= 0")
        self.n = n
        self._i = 0
        self._a, self._b = 0, 1

    def __iter__(self):
        """Ітератор повертає сам себе."""
        return self

    def __next__(self):
        """Наступне число або StopIteration."""
        if self._i >= self.n:
            raise StopIteration
        self._i += 1
        value = self._a
        self._a, self._b = self._b, self._a + self._b
        return value


class Countdown:
    """Ітерований об'єкт: n, n-1, ..., 1; кожен обхід — новий."""

    def __init__(self, n):
        if n < 0:
            raise ValueError("n має бути >= 0")
        self.n = n

    def __iter__(self):
        """Щоразу створює новий незалежний обхід."""
        i = self.n
        while i > 0:
            yield i
            i -= 1
