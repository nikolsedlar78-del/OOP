"""Задача 1.1 — клас Point."""

import math


def _is_number(value):
    """Перевіряє, що значення — число (int або float), але не bool."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Point:
    """Точка на площині з координатами (x, y).

    Атрибути:
        x (float): координата по осі X.
        y (float): координата по осі Y.

    Методи:
        distance_to(other): відстань до іншої точки.
        move(dx, dy): зсув точки на (dx, dy).
        is_origin(): чи є точка початком координат (0, 0).
    """

    def __init__(self, x=0, y=0):
        if not _is_number(x) or not _is_number(y):
            raise TypeError("Координати мають бути числами")
        self.x = x
        self.y = y

    def distance_to(self, other):
        """Повертає евклідову відстань до іншої точки."""
        if not isinstance(other, Point):
            raise TypeError("other має бути об'єктом Point")
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx, dy):
        """Зсуває точку на (dx, dy)."""
        if not _is_number(dx) or not _is_number(dy):
            raise TypeError("dx і dy мають бути числами")
        self.x += dx
        self.y += dy

    def is_origin(self):
        """Повертає True, якщо точка збігається з початком координат."""
        return self.x == 0 and self.y == 0

    def __repr__(self):
        return f"Point({self.x}, {self.y})"
