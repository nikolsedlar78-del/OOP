"""Задача 2.6 — клас Ticket."""


class Ticket:
    """Квиток з унікальним зростаючим ``id`` (лічильник — атрибут класу)."""

    _next_id = 1

    def __init__(self, title="Без назви"):
        """Створює квиток і присвоює йому наступний ``id``."""
        if not isinstance(title, str):
            raise TypeError("Назва має бути рядком")
        if not title.strip():
            raise ValueError("Назва не може бути порожньою")
        self.title = title.strip()
        self.id = Ticket._next_id
        Ticket._next_id += 1

    @classmethod
    def created(cls):
        """Повертає кількість створених квитків."""
        return Ticket._next_id - 1

    @classmethod
    def reset(cls):
        """Скидає лічильник (корисно для тестів)."""
        Ticket._next_id = 1

    def __repr__(self):
        return f"Ticket(id={self.id}, title={self.title!r})"
