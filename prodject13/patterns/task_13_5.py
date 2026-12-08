"""Задача 13.5 — патерн Decorator."""

from abc import ABC, abstractmethod


class Beverage(ABC):
    """Абстракція напою: з нею працює і клієнт, і декоратори."""

    @abstractmethod
    def description(self):
        """Повертає опис напою."""

    @abstractmethod
    def cost(self):
        """Повертає ціну напою."""


class Espresso(Beverage):
    """Базовий напій: еспресо."""

    def description(self):
        return "Еспресо"

    def cost(self):
        return 40


class Tea(Beverage):
    """Базовий напій: чай."""

    def description(self):
        return "Чай"

    def cost(self):
        return 30


class AddOn(Beverage):
    """Базовий клас декораторів-добавок (патерн Decorator).

    Загортає будь-який Beverage (зокрема вже загорнутий), додає до опису
    назву добавки, а до ціни — її вартість. Порядок і кількість застосувань
    довільні: Sugar(Sugar(Tea())) — подвійний цукор.
    """

    NAME = ""
    PRICE = 0

    def __init__(self, beverage):
        if not isinstance(beverage, Beverage):
            raise TypeError("Загортати можна лише об'єкт Beverage")
        self._beverage = beverage

    def description(self):
        return f"{self._beverage.description()}, {self.NAME}"

    def cost(self):
        return self._beverage.cost() + self.PRICE


class Milk(AddOn):
    """Молоко (+10)."""

    NAME = "молоко"
    PRICE = 10


class Sugar(AddOn):
    """Цукор (+5)."""

    NAME = "цукор"
    PRICE = 5


class Caramel(AddOn):
    """Карамель (+15)."""

    NAME = "карамель"
    PRICE = 15


def order_line(beverage):
    """Клієнтський код: працює з будь-яким Beverage."""
    return f"{beverage.description()} — {beverage.cost()} грн"


def main():
    """Демонстрація, зокрема нова добавка без зміни наявних класів."""
    print("13.5:", order_line(Caramel(Milk(Espresso()))))
    print("      ", order_line(Sugar(Sugar(Tea()))))

    class Cinnamon(AddOn):  # нова добавка — лише новий клас
        NAME = "кориця"
        PRICE = 8

    drink = Cinnamon(Sugar(Tea()))
    assert drink.cost() == 43
    assert drink.description() == "Чай, цукор, кориця"


if __name__ == "__main__":
    main()
