"""Задача 1.2 — клас Rectangle."""


class Rectangle:
    """Прямокутник із шириною та висотою.

    Атрибути:
        width (float): ширина (> 0).
        height (float): висота (> 0).

    Методи:
        area(): площа.
        perimeter(): периметр.
        is_square(): чи є прямокутник квадратом.
    """

    def __init__(self, width, height):
        for name, value in (("width", width), ("height", height)):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"{name} має бути числом")
            if value <= 0:
                raise ValueError(f"{name} має бути більшою за нуль")
        self.width = width
        self.height = height

    def area(self):
        """Повертає площу прямокутника."""
        return self.width * self.height

    def perimeter(self):
        """Повертає периметр прямокутника."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Повертає True, якщо ширина дорівнює висоті."""
        return self.width == self.height

    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"
