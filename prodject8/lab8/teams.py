"""Задача 8.4: Employee і Team (агрегація «багато до багатьох»)."""
from .validation import require_str, require_number


class Employee:
    """Працівник, що може входити в кілька команд.

    Зв'язок: АГРЕГАЦІЯ з Team (двосторонній зв'язок, незалежні часи життя).
    """

    def __init__(self, name, salary):
        self.name = require_str(name, "name")
        self._salary = require_number(salary, "salary", minimum=0)
        self._teams = []

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        self._salary = require_number(value, "salary", minimum=0)

    def teams(self):
        """Команди працівника (кортеж)."""
        return tuple(self._teams)

    # Лише для Team: підтримка зворотного боку зв'язку.
    def _attach(self, team):
        self._teams.append(team)

    def _detach(self, team):
        self._teams.remove(team)


class Team:
    """Команда працівників.

    Зв'язок: АГРЕГАЦІЯ з Employee. add_member/remove_member оновлюють обидва боки.
    """

    def __init__(self, name):
        self.name = require_str(name, "name")
        self._members = []

    def add_member(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("member must be an Employee")
        if any(m is employee for m in self._members):
            raise ValueError("employee is already in the team")
        self._members.append(employee)
        employee._attach(self)

    def remove_member(self, employee):
        if not any(m is employee for m in self._members):
            raise ValueError("employee is not in the team")
        self._members.remove(employee)
        employee._detach(self)

    def members(self):
        """Учасники команди (кортеж)."""
        return tuple(self._members)

    def total_salary(self):
        return sum(m.salary for m in self._members)

    def __len__(self):
        return len(self._members)
