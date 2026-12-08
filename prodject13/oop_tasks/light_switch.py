"""Задача 1.6 — клас LightSwitch."""


class LightSwitch:
    """Вимикач світла зі статистикою перемикань.

    Спочатку вимкнений. Кожне перемикання збільшує лічильник.

    Методи:
        toggle(): перемкнути стан.
        is_on(): чи увімкнено.
        switches(): скільки разів перемикали.
    """

    def __init__(self, is_on=False):
        if not isinstance(is_on, bool):
            raise TypeError("is_on має бути булевим значенням")
        self._is_on = is_on
        self._switches = 0

    def toggle(self):
        """Перемикає стан на протилежний і рахує перемикання."""
        self._is_on = not self._is_on
        self._switches += 1

    def is_on(self):
        """Повертає True, якщо вимикач увімкнений."""
        return self._is_on

    def switches(self):
        """Повертає кількість перемикань."""
        return self._switches

    def __repr__(self):
        state = "увімкнено" if self._is_on else "вимкнено"
        return f"LightSwitch({state}, перемикань: {self._switches})"
