"""Задача 5.4: Shape -> Rectangle -> Square."""
from .validation import require_number


class Shape:
    """Базова фігура. area() задають нащадки."""

    def area(self):
        raise NotImplementedError("subclasses must implement area()")


class Rectangle(Shape):
    """Прямокутник зі сторонами width і height (> 0)."""

    def __init__(self, width, height):
        super().__init__()
        self.width = require_number(width, "width", positive=True)
        self.height = require_number(height, "height", positive=True)

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Square(Rectangle):
    """Квадрат: конструктор Rectangle викликається з однаковими сторонами."""

    def __init__(self, side):
        super().__init__(side, side)

    @property
    def side(self):
        return self.width
