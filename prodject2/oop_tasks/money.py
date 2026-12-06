"""Задача 2.7 — клас Money."""

import math
import re
from decimal import Decimal, ROUND_HALF_UP


class Money:
    """Сума грошей у копійках (ціле невід'ємне число)."""

    def __init__(self, kopecks):
        """Створює суму з кількості копійок."""
        if isinstance(kopecks, bool) or not isinstance(kopecks, int):
            raise TypeError("Копійки мають бути цілим числом")
        if kopecks < 0:
            raise ValueError("Сума не може бути від'ємною")
        self.kopecks = kopecks

    @classmethod
    def from_float(cls, x):
        """Створює суму з гривень (``12.5`` → 1250 коп.), округлення до копійки."""
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("Очікується число")
        if not math.isfinite(x):
            raise ValueError("Число має бути скінченним")
        value = Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return cls(int(value * 100))

    @classmethod
    def from_string(cls, text):
        """Створює суму з рядка на кшталт ``"12.50"`` (допускається й кома)."""
        if not isinstance(text, str):
            raise TypeError("Очікується рядок")
        cleaned = text.strip().replace(",", ".")
        if not re.fullmatch(r"\d+(\.\d{1,2})?", cleaned):
            raise ValueError("Формат суми: 12.50")
        whole, _, frac = cleaned.partition(".")
        return cls(int(whole) * 100 + int(frac.ljust(2, "0")))

    def to_float(self):
        """Повертає суму в гривнях як ``float``."""
        return self.kopecks / 100

    def __eq__(self, other):
        return isinstance(other, Money) and self.kopecks == other.kopecks

    def __hash__(self):
        return hash(self.kopecks)

    def __str__(self):
        return f"{self.kopecks // 100}.{self.kopecks % 100:02d} грн"

    def __repr__(self):
        return f"Money({self.kopecks})"
