"""Задача 2.8 — клас Person."""


class Person:
    """Людина з іменем та прізвищем."""

    def __init__(self, first_name, last_name):
        """Створює людину. Імена мають бути непорожніми рядками."""
        for value in (first_name, last_name):
            if not isinstance(value, str):
                raise TypeError("Ім'я та прізвище мають бути рядками")
            if not value.strip():
                raise ValueError("Ім'я та прізвище не можуть бути порожніми")
        self.first_name = first_name.strip()
        self.last_name = last_name.strip()

    @classmethod
    def from_full_name(cls, full_name):
        """Створює людину з рядка ``"Іван Коваль"`` (рівно два слова)."""
        if not isinstance(full_name, str):
            raise TypeError("Очікується рядок")
        parts = full_name.split()
        if len(parts) != 2:
            raise ValueError("Очікується рівно два слова: ім'я та прізвище")
        return cls(*parts)

    def full_name(self):
        """Повертає ``"Ім'я Прізвище"``."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Повертає ініціали, напр. ``"І.К."``."""
        return f"{self.first_name[0].upper()}.{self.last_name[0].upper()}."

    def __repr__(self):
        return f"Person({self.first_name!r}, {self.last_name!r})"
