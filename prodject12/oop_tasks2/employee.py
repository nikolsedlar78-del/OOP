"""Задача 2.1 — клас Employee."""


class Employee:
    """Працівник з іменем і зарплатою.

    Атрибут класу:
        count (int): скільки об'єктів Employee створено загалом.

    Атрибути екземпляра:
        name (str): ім'я.
        salary (float): зарплата (>= 0), за замовчуванням 10000.

    Методи:
        raise_salary(percent): підвищити зарплату на percent відсотків.
    """

    count = 0

    def __init__(self, name, salary=10000):
        """Створює працівника і збільшує лічильник Employee.count."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я має бути непорожнім рядком")
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise TypeError("Зарплата має бути числом")
        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")
        self.name = name
        self.salary = salary
        # Через ім'я класу, щоб змінювати спільний лічильник, а не
        # створювати атрибут екземпляра.
        Employee.count += 1

    def raise_salary(self, percent):
        """Підвищує зарплату на percent відсотків (percent >= 0).

        Повертає нову зарплату (округлену до копійок).
        """
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise TypeError("Відсоток має бути числом")
        if percent < 0:
            raise ValueError("Відсоток підвищення не може бути від'ємним")
        self.salary = round(self.salary * (1 + percent / 100), 2)
        return self.salary

    def __repr__(self):
        return f"Employee({self.name!r}, {self.salary})"
