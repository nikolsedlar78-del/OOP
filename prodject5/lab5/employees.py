"""Задача 5.3: Employee -> Manager, Developer; total_payroll."""
from .validation import require_str, require_number, require_int


class Employee:
    """Працівник з ім'ям і ставкою; pay() повертає виплату."""

    def __init__(self, name, rate):
        self.name = require_str(name, "name")
        self.rate = require_number(rate, "rate", minimum=0)

    def pay(self):
        """Базова виплата дорівнює ставці."""
        return self.rate


class Manager(Employee):
    """Менеджер: ставка + бонус."""

    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)
        self.bonus = require_number(bonus, "bonus", minimum=0)

    def pay(self):
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник: ставка + надбавка за рівень (LEVEL_STEP за кожен рівень)."""

    LEVEL_STEP = 200

    def __init__(self, name, rate, level):
        super().__init__(name, rate)
        self.level = require_int(level, "level", minimum=1, maximum=5)

    def pay(self):
        return super().pay() + self.LEVEL_STEP * self.level


def total_payroll(employees):
    """Сума виплат списку працівників; TypeError для не-Employee."""
    total = 0
    for e in employees:
        if not isinstance(e, Employee):
            raise TypeError(f"expected Employee, got {type(e).__name__}")
        total += e.pay()
    return total
