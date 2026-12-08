"""Задача 2.7 — клас Money."""

import math
import re
from decimal import ROUND_HALF_UP, Decimal

_AMOUNT_RE = re.compile(r"^\d+(\.\d{1,2})?$")


class Money:
    """Грошова сума в гривнях, що зберігається в копійках (ціле число).

    Зберігання в копійках уникає похибок дробових чисел.

    Атрибути:
        kopecks (int): сума в копійках (>= 0).

    Методи:
        from_float(x): створити з числа в гривнях (classmethod).
        from_string("12.50"): створити з рядка (classmethod).
        to_float(): сума в гривнях як число.
        __str__: рядок виду "12.50 грн".
    """

    def __init__(self, kopecks=0):
        """Створює суму з цілої кількості копійок (>= 0)."""
        if isinstance(kopecks, bool) or not isinstance(kopecks, int):
            raise TypeError("Копійки мають бути цілим числом")
        if kopecks < 0:
            raise ValueError("Сума не може бути від'ємною")
        self.kopecks = kopecks

    @classmethod
    def from_float(cls, x):
        """Створює суму з числа в гривнях (округлення до копійки)."""
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("Сума має бути числом")
        if isinstance(x, float) and not math.isfinite(x):
            raise ValueError("Сума має бути скінченним числом")
        if x < 0:
            raise ValueError("Сума не може бути від'ємною")
        # Decimal(str(x)) дає 0.29 -> 29 коп. (а не 28 через двійкову похибку).
        kopecks = (Decimal(str(x)) * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP)
        return cls(int(kopecks))

    @classmethod
    def from_string(cls, text):
        """Створює суму з рядка "12.50" (також "12,50", "12", "0.5")."""
        if not isinstance(text, str):
            raise TypeError("Сума має бути рядком")
        cleaned = text.strip().replace(",", ".")
        if not _AMOUNT_RE.match(cleaned):
            raise ValueError('Очікується сума виду "12.50"')
        return cls(int(Decimal(cleaned) * 100))

    def to_float(self):
        """Повертає суму в гривнях як число."""
        return self.kopecks / 100

    def __str__(self):
        return f"{self.kopecks // 100}.{self.kopecks % 100:02d} грн"

    def __repr__(self):
        return f"Money({self.kopecks})"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.kopecks == other.kopecks

    def __hash__(self):
        return hash(self.kopecks)
