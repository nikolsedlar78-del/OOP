"""Задача 5.6: Person -> Student, Teacher; students_only."""
from .validation import require_str, require_int


class Person:
    """Людина: прізвище і вік (0..150)."""

    def __init__(self, surname, age):
        self.surname = require_str(surname, "surname")
        self.age = require_int(age, "age", minimum=0, maximum=150)

    def info(self):
        return f"{self.surname}, {self.age} y.o."


class Student(Person):
    """Студент: додає групу."""

    def __init__(self, surname, age, group):
        super().__init__(surname, age)
        self.group = require_str(group, "group")

    def info(self):
        return super().info() + f", group {self.group}"


class Teacher(Person):
    """Викладач: додає кафедру."""

    def __init__(self, surname, age, department):
        super().__init__(surname, age)
        self.department = require_str(department, "department")

    def info(self):
        return super().info() + f", dept. {self.department}"


def students_only(people):
    """Повертає зі списку лише студентів (через isinstance)."""
    return [p for p in people if isinstance(p, Student)]
