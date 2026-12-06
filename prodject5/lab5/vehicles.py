"""Задача 5.2: Vehicle -> Car, Bike, Truck."""
from .validation import require_str, require_number


class Vehicle:
    """Транспортний засіб: марка і швидкість. wheels() задають нащадки."""

    def __init__(self, brand, speed):
        self.brand = require_str(brand, "brand")
        self.speed = require_number(speed, "speed", minimum=0)

    def wheels(self):
        """Кількість коліс; у базовому класі не реалізована."""
        raise NotImplementedError("subclasses must implement wheels()")

    def describe(self):
        """Базовий опис для розширення в нащадках."""
        return f"{self.brand}, {self.speed} km/h, {self.wheels()} wheels"


class Car(Vehicle):
    """Легкове авто: 4 колеса."""

    def wheels(self):
        return 4

    def describe(self):
        return "Car: " + super().describe()


class Bike(Vehicle):
    """Велосипед: 2 колеса."""

    def wheels(self):
        return 2

    def describe(self):
        return "Bike: " + super().describe()


class Truck(Vehicle):
    """Вантажівка: 6 коліс і вантажопідйомність (тонн)."""

    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)
        self.capacity = require_number(capacity, "capacity", positive=True)

    def wheels(self):
        return 6

    def describe(self):
        return "Truck: " + super().describe() + f", capacity {self.capacity} t"
