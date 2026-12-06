"""Задача 5.1: Animal -> Dog, Cat, Cow."""
from .validation import require_str, require_number


class Animal:
    """Базова тварина з ім'ям. Нащадки реалізують speak()."""

    def __init__(self, name):
        self.name = require_str(name, "name")

    def speak(self):
        """Звук тварини; у базовому класі не реалізований."""
        raise NotImplementedError("subclasses must implement speak()")

    def intro(self):
        """Представлення; використовує speak() нащадка (поліморфізм)."""
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    """Собака: додає породу."""

    def __init__(self, name, breed="mixed"):
        super().__init__(name)
        self.breed = require_str(breed, "breed")

    def speak(self):
        return "Woof!"

    def intro(self):
        return super().intro() + f" (breed: {self.breed})"


class Cat(Animal):
    """Кіт: додає ознаку домашнього."""

    def __init__(self, name, indoor=True):
        super().__init__(name)
        if not isinstance(indoor, bool):
            raise ValueError("indoor must be a bool")
        self.indoor = indoor

    def speak(self):
        return "Meow!"


class Cow(Animal):
    """Корова: додає надій молока (літрів на день)."""

    def __init__(self, name, milk_liters=0):
        super().__init__(name)
        self.milk_liters = require_number(milk_liters, "milk_liters", minimum=0)

    def speak(self):
        return "Moo!"

    def intro(self):
        return super().intro() + f" and gives {self.milk_liters} l of milk"
