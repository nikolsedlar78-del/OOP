"""Задача 8.2: Computer із частин CPU, RAM, Disk."""
from .validation import require_str, require_number


class Part:
    """Комп'ютерна частина: назва, характеристика, ціна (лише читання)."""

    UNIT = ""

    def __init__(self, name, value, price):
        self._name = require_str(name, "name")
        self._value = require_number(value, "value", positive=True)
        self._price = require_number(price, "price", minimum=0)

    @property
    def name(self):
        return self._name

    @property
    def value(self):
        return self._value

    @property
    def price(self):
        return self._price

    def describe(self):
        return f"{self._name} ({self._value:g} {self.UNIT})"


class CPU(Part):
    """Процесор; характеристика — частота, ГГц."""

    UNIT = "GHz"


class RAM(Part):
    """Оперативна пам'ять; характеристика — обсяг, ГБ."""

    UNIT = "GB"


class Disk(Part):
    """Диск; характеристика — обсяг, ГБ."""

    UNIT = "GB"


class Computer:
    """Комп'ютер із процесора, пам'яті та диска.

    Зв'язок: КОМПОЗИЦІЯ. Частини створює сам Computer зі словників-специфікацій
    (ключі name, value, price); посилань на частини назовні він не віддає.
    """

    def __init__(self, cpu, ram, disk):
        for spec in (cpu, ram, disk):
            if not isinstance(spec, dict):
                raise TypeError("each part spec must be a dict")
        self._cpu = CPU(**cpu)
        self._ram = RAM(**ram)
        self._disk = Disk(**disk)

    def _parts(self):
        return (("CPU", self._cpu), ("RAM", self._ram), ("Disk", self._disk))

    def total_price(self):
        """Сума цін усіх частин."""
        return sum(p.price for _, p in self._parts())

    def spec(self):
        """Текстова специфікація з цінами та підсумком."""
        lines = [f"{label}: {p.describe()} - {p.price:.2f}" for label, p in self._parts()]
        lines.append(f"Total: {self.total_price():.2f}")
        return "\n".join(lines)
