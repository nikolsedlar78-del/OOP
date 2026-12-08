"""Задача 11.6 (L): Square не є підтипом змінного Rectangle."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, replace


# ---------- ПОГАНИЙ КОД: Square(Rectangle) ламає очікування ----------
class LegacyRectangle:
    def __init__(self, w, h):
        self.width, self.height = w, h

    def set_width(self, w):
        self.width = w

    def set_height(self, h):
        self.height = h

    def area(self):
        return self.width * self.height


class LegacySquare(LegacyRectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, w):
        self.width = self.height = w

    def set_height(self, h):
        self.width = self.height = h


def legacy_stretch(rect):
    """Очікує, що площа стане 5*4 = 20."""
    rect.set_width(5)
    rect.set_height(4)
    return rect.area()


# ---------- ПІСЛЯ РЕФАКТОРИНГУ: незмінні фігури, спільний лише Shape ----------
class Shape(ABC):
    """Спільний контракт: будь-яка фігура має площу."""

    @abstractmethod
    def area(self):
        """Площа фігури."""


@dataclass(frozen=True)
class Rectangle(Shape):
    """Незмінний прямокутник."""

    width: float
    height: float

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("сторони мають бути додатними")

    def area(self):
        return self.width * self.height

    def with_width(self, w):
        """Новий прямокутник з іншою шириною."""
        return replace(self, width=w)

    def with_height(self, h):
        """Новий прямокутник з іншою висотою."""
        return replace(self, height=h)


@dataclass(frozen=True)
class Square(Shape):
    """Незмінний квадрат (не успадковує Rectangle)."""

    side: float

    def __post_init__(self):
        if self.side <= 0:
            raise ValueError("сторона має бути додатною")

    def area(self):
        return self.side ** 2


def stretch(rect):
    """Повертає прямокутник 5×4; приймає лише Rectangle (інакше TypeError)."""
    if not isinstance(rect, Rectangle):
        raise TypeError("stretch працює лише з Rectangle")
    return rect.with_width(5).with_height(4)


def total_area(shapes):
    """Сума площ будь-яких Shape — підстановка коректна для всіх підтипів."""
    return sum(s.area() for s in shapes)
