"""Задача 6.1: Shape -> Circle, Rectangle, Triangle; total_area, largest, sort_by_area."""
import math

from .validation import require_number


class Shape:
    """Базова фігура з інтерфейсом area() і perimeter()."""

    def area(self):
        """Площа фігури."""
        raise NotImplementedError("subclasses must implement area()")

    def perimeter(self):
        """Периметр фігури."""
        raise NotImplementedError("subclasses must implement perimeter()")


class Circle(Shape):
    """Коло з радіусом radius (> 0)."""

    def __init__(self, radius):
        self.radius = require_number(radius, "radius", positive=True)

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Прямокутник зі сторонами width і height (> 0)."""

    def __init__(self, width, height):
        self.width = require_number(width, "width", positive=True)
        self.height = require_number(height, "height", positive=True)

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Triangle(Shape):
    """Трикутник за трьома сторонами; вироджений (a + b <= c) заборонено."""

    def __init__(self, a, b, c):
        self.a = require_number(a, "a", positive=True)
        self.b = require_number(b, "b", positive=True)
        self.c = require_number(c, "c", positive=True)
        x, y, z = sorted((self.a, self.b, self.c))
        if x + y <= z:
            raise ValueError("triangle inequality violated")

    def area(self):
        """Площа за формулою Герона."""
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def perimeter(self):
        return self.a + self.b + self.c


def total_area(shapes):
    """Сума площ усіх фігур (0 для порожнього списку)."""
    return sum(s.area() for s in shapes)


def largest(shapes):
    """Фігура з найбільшою площею; ValueError для порожнього списку."""
    shapes = list(shapes)
    if not shapes:
        raise ValueError("no shapes given")
    return max(shapes, key=lambda s: s.area())


def sort_by_area(shapes, reverse=False):
    """Новий список фігур, відсортований за площею."""
    return sorted(shapes, key=lambda s: s.area(), reverse=reverse)
