"""Задача 2.10 — клас Registry."""


class Registry:
    """Об'єкт з іменем, який запам'ятовується у спільному списку класу.

    Атрибут класу:
        _instances (list): усі створені екземпляри (спільний для класу).

    Атрибут екземпляра:
        name (str): ім'я об'єкта.

    Методи:
        all(): список усіх екземплярів (classmethod).
        find(name): перший екземпляр із таким ім'ям або None (classmethod).
        clear(): забути всі екземпляри (classmethod).
    """

    _instances = []

    def __init__(self, name):
        """Створює об'єкт і додає його до реєстру."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я має бути непорожнім рядком")
        self.name = name
        Registry._instances.append(self)

    @classmethod
    def all(cls):
        """Повертає копію списку всіх екземплярів."""
        return list(cls._instances)

    @classmethod
    def find(cls, name):
        """Повертає перший екземпляр з іменем name або None."""
        for instance in cls._instances:
            if instance.name == name:
                return instance
        return None

    @classmethod
    def clear(cls):
        """Очищає реєстр (самі об'єкти не знищуються)."""
        cls._instances.clear()

    def __repr__(self):
        return f"Registry({self.name!r})"
