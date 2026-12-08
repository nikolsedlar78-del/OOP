"""Задача 11.9 (S + O): «божественний» Employee → Payroll зі стратегіями."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


# ---------- ПОГАНИЙ КОД ----------
class LegacyEmployee:
    def __init__(self, name, position, base):
        self.name, self.position, self.base = name, position, base

    def salary(self):
        if self.position == "developer":
            return self.base * 1.2
        elif self.position == "manager":
            return self.base * 1.5 + 500
        elif self.position == "intern":
            return self.base * 0.5
        raise ValueError(f"невідома посада: {self.position}")

    def save_to_db(self, db):
        db[self.name] = {"position": self.position, "salary": self.salary()}

    def payslip(self):
        return f"Payslip: {self.name} ({self.position}) - {self.salary():.2f}"


# ---------- ПІСЛЯ РЕФАКТОРИНГУ ----------
@dataclass(frozen=True)
class Employee:
    """Лише дані про співробітника."""

    name: str
    position: str
    base: float


class UnknownPositionError(ValueError):
    """Для посади немає стратегії (атрибут: position)."""

    def __init__(self, position):
        self.position = position
        super().__init__(f"невідома посада: {position}")


class SalaryStrategy(ABC):
    """Стратегія розрахунку зарплати."""

    @abstractmethod
    def calculate(self, base):
        """Повертає зарплату за базовою ставкою."""


class DeveloperSalary(SalaryStrategy):
    def calculate(self, base):
        return base * 1.2


class ManagerSalary(SalaryStrategy):
    def calculate(self, base):
        return base * 1.5 + 500


class InternSalary(SalaryStrategy):
    def calculate(self, base):
        return base * 0.5


def default_strategies():
    """Набір стратегій за замовчуванням: {посада: стратегія}."""
    return {"developer": DeveloperSalary(), "manager": ManagerSalary(),
            "intern": InternSalary()}


class EmployeeRepository(ABC):
    """Абстракція збереження."""

    @abstractmethod
    def save(self, employee, salary):
        """Зберігає співробітника із зарплатою."""


class InMemoryEmployeeRepository(EmployeeRepository):
    """Збереження в словнику."""

    def __init__(self):
        self.db = {}

    def save(self, employee, salary):
        self.db[employee.name] = {"position": employee.position, "salary": salary}


class PayslipFormatter:
    """Формує розрахунковий лист."""

    def format(self, employee, salary):
        return f"Payslip: {employee.name} ({employee.position}) - {salary:.2f}"


class Payroll:
    """Оркестратор: стратегія → репозиторій → форматувальник."""

    def __init__(self, strategies, repository, formatter):
        self._strategies = dict(strategies)
        self._repo = repository
        self._formatter = formatter

    def process(self, employee):
        """Рахує, зберігає й повертає розрахунковий лист."""
        try:
            strategy = self._strategies[employee.position]
        except KeyError:
            raise UnknownPositionError(employee.position) from None
        salary = strategy.calculate(employee.base)
        self._repo.save(employee, salary)
        return self._formatter.format(employee, salary)
