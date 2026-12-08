"""Задача 2.3 — клас Date."""

import re

_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
_DATE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")


class Date:
    """Календарна дата (рік, місяць, день) за григоріанським календарем.

    Атрибути:
        year (int): рік (>= 1).
        month (int): місяць (1..12).
        day (int): день (1..кількість днів у місяці).

    Методи:
        from_string("РРРР-ММ-ДД"): створити з рядка (classmethod).
        is_leap(year): чи високосний рік (staticmethod).
        days_in_month(): кількість днів у місяці цієї дати.
    """

    def __init__(self, year, month, day):
        """Створює дату; неіснуюча дата — ValueError."""
        for name, value in (("year", year), ("month", month), ("day", day)):
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} має бути цілим числом")
        if year < 1:
            raise ValueError("Рік має бути не меншим за 1")
        if not 1 <= month <= 12:
            raise ValueError("Місяць має бути в межах 1..12")
        self.year = year
        self.month = month
        if not 1 <= day <= self.days_in_month():
            raise ValueError("Такого дня в цьому місяці немає")
        self.day = day

    @classmethod
    def from_string(cls, text):
        """Створює дату з рядка формату "РРРР-ММ-ДД"."""
        if not isinstance(text, str):
            raise TypeError("Дата має бути рядком")
        match = _DATE_RE.match(text.strip())
        if not match:
            raise ValueError('Очікується формат "РРРР-ММ-ДД"')
        year, month, day = (int(part) for part in match.groups())
        return cls(year, month, day)

    @staticmethod
    def is_leap(year):
        """Повертає True, якщо year — високосний рік."""
        if isinstance(year, bool) or not isinstance(year, int):
            raise TypeError("Рік має бути цілим числом")
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self):
        """Повертає кількість днів у місяці цієї дати."""
        if self.month == 2 and Date.is_leap(self.year):
            return 29
        return _DAYS[self.month - 1]

    def __str__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"
