"""Задача 12.5 — High Cohesion.

Було «клас-звалище» Helper: середнє, медіана, slugify, кількість слів,
високосний рік, дні в місяці — шість несумісних обов'язків.
Стало три зв'язні класи, кожен про одну тему.
"""

import re
import statistics

from ._check import raises


class Stats:
    """Обчислює статистику числових послідовностей.

    GRASP: High Cohesion. Усі методи працюють з однією темою — числами.
    """

    @staticmethod
    def mean(values):
        """Повертає середнє арифметичне; для порожнього списку — ValueError."""
        values = list(values)
        if not values:
            raise ValueError("Порожня послідовність")
        return sum(values) / len(values)

    @staticmethod
    def median(values):
        """Повертає медіану; для порожнього списку — ValueError."""
        values = list(values)
        if not values:
            raise ValueError("Порожня послідовність")
        return statistics.median(values)


class TextTools:
    """Обробляє текстові рядки.

    GRASP: High Cohesion. Усі методи працюють з однією темою — текстом.
    """

    @staticmethod
    def slugify(text):
        """Перетворює "Hello, World!" на "hello-world"."""
        words = re.findall(r"\w+", text.lower())
        return "-".join(words)

    @staticmethod
    def word_count(text):
        """Повертає кількість слів у тексті."""
        return len(text.split())


class Calendar:
    """Відповідає на календарні питання про роки та місяці.

    GRASP: High Cohesion. Усі методи працюють з однією темою — календарем.
    """

    _DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    @staticmethod
    def is_leap(year):
        """Повертає True для високосного року."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @staticmethod
    def days_in_month(year, month):
        """Повертає кількість днів у місяці (1..12) заданого року."""
        if not 1 <= month <= 12:
            raise ValueError("Місяць має бути в межах 1..12")
        if month == 2 and Calendar.is_leap(year):
            return 29
        return Calendar._DAYS[month - 1]


def main():
    """Демонстрація та перевірки."""
    assert Stats.mean([1, 2, 3, 4]) == 2.5
    assert Stats.median([5, 1, 3]) == 3 and Stats.median([1, 2, 3, 4]) == 2.5
    assert raises(ValueError, Stats.mean, [])
    assert TextTools.slugify("Hello, World!") == "hello-world"
    assert TextTools.word_count("  a b   c ") == 3
    assert TextTools.word_count("") == 0
    assert Calendar.is_leap(2000) and not Calendar.is_leap(1900)
    assert Calendar.days_in_month(2024, 2) == 29
    assert Calendar.days_in_month(2023, 2) == 28
    assert raises(ValueError, Calendar.days_in_month, 2024, 13)
    print("12.5: Stats, TextTools, Calendar працюють незалежно")


if __name__ == "__main__":
    main()
