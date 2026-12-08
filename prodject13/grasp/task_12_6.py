"""Задача 12.6 — Polymorphism.

Інтерпретація знижок: Child платить 50 % базової ціни, Senior — 70 %,
Group(size) — size × базова ціна з 10 % знижкою.
"""

from ._check import raises


class TicketType:
    """Базовий тип квитка: кожен нащадок сам вміє назвати свою ціну.

    GRASP: Polymorphism. Поведінка, що залежить від типу (ціна), винесена в
    метод price() нащадків замість розгалужень if/elif у клієнтському коді.
    """

    def price(self, base):
        """Повертає ціну цього квитка при базовій ціні base."""
        raise NotImplementedError


class Adult(TicketType):
    """Дорослий квиток: повна ціна."""

    def price(self, base):
        return base


class Child(TicketType):
    """Дитячий квиток: 50 % ціни."""

    def price(self, base):
        return base * 0.5


class Senior(TicketType):
    """Квиток для пенсіонера: 70 % ціни."""

    def price(self, base):
        return base * 0.7


class Group(TicketType):
    """Груповий квиток на size осіб зі знижкою 10 %.

    Додано без жодних змін у функції total() (принцип відкритості/закритості).
    """

    def __init__(self, size):
        if isinstance(size, bool) or not isinstance(size, int):
            raise TypeError("Розмір групи має бути цілим числом")
        if size < 1:
            raise ValueError("Група має містити хоча б одну особу")
        self._size = size

    def price(self, base):
        return self._size * base * 0.9


def total(tickets, base):
    """Повертає суму цін квитків.

    GRASP: Polymorphism. Тут немає if за типом квитка: кожен об'єкт сам
    обчислює ціну у price(). Новий тип не вимагає змін у цій функції.
    """
    if base < 0:
        raise ValueError("Базова ціна не може бути від'ємною")
    return round(sum(ticket.price(base) for ticket in tickets), 2)


def main():
    """Демонстрація та перевірки."""
    assert total([Adult(), Child(), Senior()], 100) == 220.0  # 100 + 50 + 70
    assert total([], 100) == 0
    assert total([Group(4)], 100) == 360.0  # 4 * 100 * 0.9
    assert total([Adult(), Group(2)], 100) == 280.0  # новий тип без змін total
    assert raises(ValueError, Group, 0)
    assert raises(ValueError, total, [Adult()], -1)
    print("12.6: Adult+Child+Senior =", total([Adult(), Child(), Senior()], 100),
          "; Group(4) =", total([Group(4)], 100))


if __name__ == "__main__":
    main()
