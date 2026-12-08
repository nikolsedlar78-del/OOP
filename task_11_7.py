"""Задача 11.7 (I): вузькі інтерфейси замість «товстого» Machine."""
from abc import ABC, abstractmethod


# ---------- ПОГАНИЙ КОД: примусові заглушки ----------
class LegacyMachine(ABC):
    @abstractmethod
    def print(self, doc): ...
    @abstractmethod
    def scan(self): ...
    @abstractmethod
    def fax(self, doc, number): ...


class LegacyOldPrinter(LegacyMachine):
    def print(self, doc):
        return f"print:{doc}"

    def scan(self):
        raise NotImplementedError("не підтримується")

    def fax(self, doc, number):
        raise NotImplementedError("не підтримується")


# ---------- ПІСЛЯ РЕФАКТОРИНГУ ----------
class Printer(ABC):
    """Уміє друкувати."""

    @abstractmethod
    def print(self, doc):
        """Друкує документ."""


class Scanner(ABC):
    """Уміє сканувати."""

    @abstractmethod
    def scan(self):
        """Повертає відсканований документ."""


class FaxSender(ABC):
    """Уміє надсилати факс."""

    @abstractmethod
    def fax(self, doc, number):
        """Надсилає документ на номер."""


class OldPrinter(Printer):
    """Лише друк."""

    def print(self, doc):
        return f"print:{doc}"


class MultiFunction(Printer, Scanner, FaxSender):
    """Багатофункціональний пристрій."""

    def print(self, doc):
        return f"print:{doc}"

    def scan(self):
        return "scanned"

    def fax(self, doc, number):
        return f"fax:{doc}->{number}"


def run_print_job(printer, doc):
    """Друкує документ; потребує лише Printer (інакше TypeError)."""
    if not isinstance(printer, Printer):
        raise TypeError("потрібен Printer")
    if not doc:
        raise ValueError("порожній документ")
    return printer.print(doc)
