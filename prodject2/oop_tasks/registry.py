"""Задача 2.10 — клас Registry."""


class Registry:
    """Об'єкт з іменем; усі створені екземпляри зберігаються у списку класу."""

    _instances = []

    def __init__(self, name):
        """Створює об'єкт і реєструє його."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name = name.strip()
        Registry._instances.append(self)

    @classmethod
    def all(cls):
        """Повертає копію списку всіх зареєстрованих екземплярів."""
        return list(cls._instances)

    @classmethod
    def find(cls, name):
        """Повертає перший екземпляр із таким іменем або ``None``."""
        for item in cls._instances:
            if item.name == name:
                return item
        return None

    @classmethod
    def clear(cls):
        """Очищає реєстр."""
        cls._instances.clear()

    def __repr__(self):
        return f"Registry({self.name!r})"
