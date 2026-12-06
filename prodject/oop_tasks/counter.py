"""Задача 1.3 — клас Counter."""


class Counter:
    """Лічильник, що починається з нуля і не буває від'ємним.

    Методи:
        increment(): збільшити на 1.
        decrement(): зменшити на 1 (не нижче 0).
        reset(): скинути до нуля.
        value(): поточне значення.
    """

    def __init__(self):
        self._value = 0

    def increment(self):
        """Збільшує лічильник на 1."""
        self._value += 1

    def decrement(self):
        """Зменшує лічильник на 1, але не нижче нуля."""
        if self._value > 0:
            self._value -= 1

    def reset(self):
        """Скидає лічильник до нуля."""
        self._value = 0

    def value(self):
        """Повертає поточне значення лічильника."""
        return self._value

    def __repr__(self):
        return f"Counter({self._value})"
