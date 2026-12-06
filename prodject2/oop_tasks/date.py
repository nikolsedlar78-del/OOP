"""Задача 2.3 — клас Date."""

import re

_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


class Date:
    """Проста дата: рік, місяць, день."""

    def __init__(self, year, month, day):
        """Створює дату та перевіряє її коректність."""
        for value in (year, month, day):
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError("Рік, місяць і день мають бути цілими числами")
        if year < 1:
            raise ValueError("Рік має бути не меншим за 1")
        if not 1 <= month <= 12:
            raise ValueError("Місяць має бути від 1 до 12")
        if not 1 <= day <= Date._month_length(year, month):
            raise ValueError("Некоректний день для цього місяця")
        self.year = year
        self.month = month
        self.day = day

    @staticmethod
    def is_leap(year):
        """Повертає ``True``, якщо рік високосний."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @staticmethod
    def _month_length(year, month):
        if month == 2 and Date.is_leap(year):
            return 29
        return _DAYS[month - 1]

    @classmethod
    def from_string(cls, text):
        """Створює дату з рядка формату ``РРРР-ММ-ДД``."""
        if not isinstance(text, str):
            raise TypeError("Очікується рядок")
        match = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text.strip())
        if not match:
            raise ValueError("Формат дати: РРРР-ММ-ДД")
        return cls(*(int(part) for part in match.groups()))

    def days_in_month(self):
        """Повертає кількість днів у місяці цієї дати."""
        return self._month_length(self.year, self.month)

    def __str__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"
