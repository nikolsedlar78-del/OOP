"""Задача 13.2 — патерн Factory (фабрика з реєстром)."""

import math
from abc import ABC, abstractmethod


def _positive(name, value):
    """Перевіряє, що value — додатне число."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} має бути числом")
    if value <= 0:
        raise ValueError(f"{name} має бути більшим за нуль")
    return value


class Shape(ABC):
    """Абстракція фігури: саме від неї залежить клієнтський код."""

    @abstractmethod
    def area(self):
        """Повертає площу."""

    @abstractmethod
    def perimeter(self):
        """Повертає периметр (довжину кола для круга)."""


class Circle(Shape):
    """Круг радіуса r."""

    def __init__(self, r):
        self._r = _positive("Радіус", r)

    def area(self):
        return math.pi * self._r ** 2

    def perimeter(self):
        return 2 * math.pi * self._r


class Rectangle(Shape):
    """Прямокутник w × h."""

    def __init__(self, w, h):
        self._w = _positive("Ширина", w)
        self._h = _positive("Висота", h)

    def area(self):
        return self._w * self._h

    def perimeter(self):
        return 2 * (self._w + self._h)


class Square(Rectangle):
    """Квадрат зі стороною a."""

    def __init__(self, a):
        super().__init__(a, a)


class ShapeFactory:
    """Фабрика фігур із реєстром видів (патерн Factory).

    Вбудовані види: circle, rect, square. Новий вид додається методом
    register() без зміни коду фабрики (принцип відкритості/закритості).
    Реєстр належить екземпляру, тому різні фабрики не впливають одна на одну.
    """

    def __init__(self):
        self._creators = {}
        self.register("circle", Circle)
        self.register("rect", Rectangle)
        self.register("square", Square)

    def register(self, kind, creator):
        """Реєструє вид kind; creator — виклик, що повертає Shape."""
        if not isinstance(kind, str) or not kind.strip():
            raise ValueError("Вид має бути непорожнім рядком")
        if not callable(creator):
            raise TypeError("creator має бути викликаним об'єктом")
        key = kind.strip().lower()
        if key in self._creators:
            raise ValueError(f"Вид {kind!r} уже зареєстрований")
        self._creators[key] = creator

    def create(self, kind, *args):
        """Створює фігуру виду kind з аргументами args."""
        if not isinstance(kind, str):
            raise TypeError("Вид має бути рядком")
        creator = self._creators.get(kind.strip().lower())
        if creator is None:
            raise ValueError(f"Невідомий вид фігури: {kind!r}")
        shape = creator(*args)
        if not isinstance(shape, Shape):
            raise TypeError("creator має повертати об'єкт Shape")
        return shape

    def kinds(self):
        """Повертає відсортований кортеж зареєстрованих видів."""
        return tuple(sorted(self._creators))


def total_area(shapes):
    """Клієнтський код: знає лише абстракцію Shape."""
    return sum(shape.area() for shape in shapes)


def main():
    """Демонстрація, зокрема розширення без зміни фабрики."""
    factory = ShapeFactory()
    shapes = [factory.create("circle", 1), factory.create("rect", 2, 3), factory.create("square", 2)]
    print(f"13.2: площа = {total_area(shapes):.2f}")

    class Triangle(Shape):  # новий вид: жодного рядка у ShapeFactory не змінено
        def __init__(self, base, height):
            self._base, self._height = _positive("base", base), _positive("height", height)

        def area(self):
            return self._base * self._height / 2

        def perimeter(self):
            raise NotImplementedError

    factory.register("triangle", Triangle)
    assert factory.create("triangle", 4, 3).area() == 6
    assert "triangle" in factory.kinds()
    print("      kinds:", factory.kinds())


if __name__ == "__main__":
    main()
