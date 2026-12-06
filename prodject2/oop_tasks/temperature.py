"""Задача 2.2 — клас Temperature."""


class Temperature:
    """Температура в градусах Цельсія (не нижче абсолютного нуля)."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius):
        """Створює температуру. Некоректне значення — ``ValueError``/``TypeError``."""
        if isinstance(celsius, bool) or not isinstance(celsius, (int, float)):
            raise TypeError("Температура має бути числом")
        if not Temperature.is_valid(celsius):
            raise ValueError("Температура нижча за абсолютний нуль")
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        """Створює температуру зі шкали Фаренгейта."""
        return cls(round((f - 32) * 5 / 9, 10))

    @classmethod
    def from_kelvin(cls, k):
        """Створює температуру зі шкали Кельвіна."""
        return cls(round(k - 273.15, 10))

    @staticmethod
    def is_valid(c):
        """Повертає ``True``, якщо ``c`` — число не нижче -273.15 °C."""
        if isinstance(c, bool) or not isinstance(c, (int, float)):
            return False
        return c >= Temperature.ABSOLUTE_ZERO

    def to_fahrenheit(self):
        """Повертає температуру у градусах Фаренгейта."""
        return self.celsius * 9 / 5 + 32

    def to_kelvin(self):
        """Повертає температуру у кельвінах."""
        return self.celsius + 273.15

    def __repr__(self):
        return f"Temperature({self.celsius})"
