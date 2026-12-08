"""Задача 11.5 (O): знижки як стратегії."""
from abc import ABC, abstractmethod


# ---------- ПОГАНИЙ КОД: кожен новий тип клієнта = правка функції ----------
def legacy_price(kind, amount):
    if kind == "regular":
        return amount
    elif kind == "vip":
        return amount * 0.8
    elif kind == "student":
        return amount * 0.9
    raise ValueError(f"невідомий тип клієнта: {kind}")


# ---------- ПІСЛЯ РЕФАКТОРИНГУ ----------
class Discount(ABC):
    """Стратегія знижки."""

    @abstractmethod
    def apply(self, amount):
        """Повертає ціну після знижки."""


class NoDiscount(Discount):
    """Без знижки (regular)."""

    def apply(self, amount):
        return amount


class VipDiscount(Discount):
    """Знижка 20 %."""

    def apply(self, amount):
        return amount * 0.8


class StudentDiscount(Discount):
    """Знижка 10 %."""

    def apply(self, amount):
        return amount * 0.9


class PriceCalculator:
    """Рахує ціну за зареєстрованими стратегіями; відкритий для розширення."""

    def __init__(self, discounts=None):
        self._discounts = dict(discounts) if discounts is not None else {
            "regular": NoDiscount(), "vip": VipDiscount(), "student": StudentDiscount()}

    def register(self, kind, discount):
        """Додає нову стратегію без зміни наявного коду."""
        self._discounts[kind] = discount

    def price(self, kind, amount):
        """Ціна для типу клієнта; ValueError для невідомого типу чи amount < 0."""
        if amount < 0:
            raise ValueError("сума не може бути від'ємною")
        try:
            discount = self._discounts[kind]
        except KeyError:
            raise ValueError(f"невідомий тип клієнта: {kind}") from None
        return discount.apply(amount)
