"""Задача 2.8 — клас Person."""


class Person:
    """Людина з ім'ям та прізвищем.

    Атрибути:
        first_name (str): ім'я.
        last_name (str): прізвище.

    Методи:
        from_full_name("Іван Коваль"): створити з рядка (classmethod).
        full_name(): "Ім'я Прізвище".
        initials(): ініціали виду "І.К.".
    """

    def __init__(self, first_name, last_name):
        """Створює людину; порожні ім'я чи прізвище — ValueError."""
        for label, value in (("Ім'я", first_name), ("Прізвище", last_name)):
            if not isinstance(value, str):
                raise TypeError(f"{label} має бути рядком")
            if not value.strip():
                raise ValueError(f"{label} не може бути порожнім")
        self.first_name = first_name.strip()
        self.last_name = last_name.strip()

    @classmethod
    def from_full_name(cls, full_name):
        """Створює людину з рядка "Ім'я Прізвище"."""
        if not isinstance(full_name, str):
            raise TypeError("Повне ім'я має бути рядком")
        parts = full_name.split()
        if len(parts) != 2:
            raise ValueError('Очікується рядок виду "Ім\'я Прізвище"')
        return cls(parts[0], parts[1])

    def full_name(self):
        """Повертає "Ім'я Прізвище"."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Повертає ініціали, наприклад "І.К."."""
        return f"{self.first_name[0].upper()}.{self.last_name[0].upper()}."

    def __repr__(self):
        return f"Person({self.first_name!r}, {self.last_name!r})"
