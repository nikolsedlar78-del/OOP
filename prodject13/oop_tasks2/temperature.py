"""Задача 2.2 — клас Temperature."""

ABSOLUTE_ZERO_C = -273.15


class Temperature:
    """Температура в градусах Цельсія.

    Атрибути:
        celsius (float): температура за Цельсієм (не нижче -273.15).

    Методи:
        from_fahrenheit(f): створити з градусів Фаренгейта (classmethod).
        from_kelvin(k): створити з кельвінів (classmethod).
        to_fahrenheit(): значення у градусах Фаренгейта.
        to_kelvin(): значення в кельвінах.
        is_valid(c): чи можлива така температура за Цельсієм (staticmethod).
    """

    def __init__(self, celsius=0):
        """Створює температуру; нижче абсолютного нуля — ValueError."""
        if isinstance(celsius, bool) or not isinstance(celsius, (int, float)):
            raise TypeError("Температура має бути числом")
        if not Temperature.is_valid(celsius):
            raise ValueError("Температура нижча за абсолютний нуль (-273.15 °C)")
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        """Створює температуру з градусів Фаренгейта."""
        if isinstance(f, bool) or not isinstance(f, (int, float)):
            raise TypeError("Температура має бути числом")
        return cls((f - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k):
        """Створює температуру з кельвінів."""
        if isinstance(k, bool) or not isinstance(k, (int, float)):
            raise TypeError("Температура має бути числом")
        return cls(k - 273.15)

    def to_fahrenheit(self):
        """Повертає температуру в градусах Фаренгейта."""
        return self.celsius * 9 / 5 + 32

    def to_kelvin(self):
        """Повертає температуру в кельвінах."""
        return self.celsius + 273.15

    @staticmethod
    def is_valid(c):
        """Повертає True, якщо c — число не нижче абсолютного нуля."""
        if isinstance(c, bool) or not isinstance(c, (int, float)):
            return False
        return c >= ABSOLUTE_ZERO_C

    def __repr__(self):
        return f"Temperature({self.celsius:.2f} °C)"
