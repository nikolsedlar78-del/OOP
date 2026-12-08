"""Задача 1.5 — клас Student."""

PASS_GRADE = 60


class Student:
    """Студент із прізвищем та списком оцінок (0..100).

    Атрибути:
        surname (str): прізвище.
        grades (list[int | float]): оцінки студента.

    Методи:
        add_grade(g): додати оцінку.
        average(): середня оцінка (None, якщо оцінок немає).
        best(): найвища оцінка (None, якщо оцінок немає).
        has_debt(): чи є оцінка нижче 60.
    """

    def __init__(self, surname, grades=None):
        if not isinstance(surname, str) or not surname.strip():
            raise ValueError("Прізвище має бути непорожнім рядком")
        self.surname = surname
        self.grades = []
        # Копіюємо оцінки через add_grade: валідація + незалежність від
        # переданого списку (і жодного спільного змінюваного значення).
        for grade in grades or []:
            self.add_grade(grade)

    def add_grade(self, g):
        """Додає оцінку g (число від 0 до 100)."""
        if isinstance(g, bool) or not isinstance(g, (int, float)):
            raise TypeError("Оцінка має бути числом")
        if not 0 <= g <= 100:
            raise ValueError("Оцінка має бути в межах 0..100")
        self.grades.append(g)

    def average(self):
        """Повертає середню оцінку або None, якщо оцінок немає."""
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)

    def best(self):
        """Повертає найвищу оцінку або None, якщо оцінок немає."""
        if not self.grades:
            return None
        return max(self.grades)

    def has_debt(self):
        """Повертає True, якщо є хоча б одна оцінка нижче 60."""
        return any(g < PASS_GRADE for g in self.grades)

    def __repr__(self):
        return f"Student({self.surname!r}, {self.grades})"
