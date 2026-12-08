"""Розширення 11.5: EmployeeDiscount у ОКРЕМОМУ файлі — task_11_5.py не змінювався."""
from task_11_5 import Discount


class EmployeeDiscount(Discount):
    """Знижка 30 % для співробітників."""

    def apply(self, amount):
        return amount * 0.7
