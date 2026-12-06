"""Задача 2.1 — клас Employee."""


class Employee:
    """Працівник з іменем і зарплатою.

    Атрибут класу ``count`` рахує всі створені об'єкти.
    """

    DEFAULT_SALARY = 10000
    count = 0

    def __init__(self, name, salary=DEFAULT_SALARY):
        """Створює працівника.

        :param name: непорожній рядок
        :param salary: невід'ємне число (за замовчуванням 10000)
        """
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise TypeError("Зарплата має бути числом")
        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self.name = name.strip()
        self.salary = salary
        Employee.count += 1

    def raise_salary(self, percent):
        """Підвищує зарплату на ``percent`` відсотків і повертає нове значення."""
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise TypeError("Відсоток має бути числом")
        if percent < 0:
            raise ValueError("Відсоток не може бути від'ємним")
        self.salary = round(self.salary * (1 + percent / 100), 2)
        return self.salary

    def __repr__(self):
        return f"Employee(name={self.name!r}, salary={self.salary})"
