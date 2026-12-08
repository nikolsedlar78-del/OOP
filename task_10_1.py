"""Задача 10.1: dataclass Point (з порівнянням) та Student."""
from dataclasses import dataclass, field


@dataclass(order=True)
class Point:
    """Точка на площині; підтримує порівняння та сортування за (x, y)."""

    x: float
    y: float


@dataclass
class Student:
    """Студент: ім'я, група та список оцінок."""

    name: str
    group: str = "КН-21"
    grades: list = field(default_factory=list)

    def average(self):
        """Середня оцінка (0.0, якщо оцінок немає)."""
        return sum(self.grades) / len(self.grades) if self.grades else 0.0
