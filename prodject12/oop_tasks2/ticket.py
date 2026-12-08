"""Задача 2.6 — клас Ticket."""


class Ticket:
    """Квиток з унікальним номером, що зростає.

    Атрибути класу:
        _next_id (int): номер, який отримає наступний квиток.
        _created (int): скільки квитків створено.

    Атрибут екземпляра:
        id (int): унікальний номер (1, 2, 3, ...).

    Методи:
        created(): скільки квитків створено загалом (classmethod).
    """

    _next_id = 1
    _created = 0

    def __init__(self):
        """Видає новому квитку наступний номер."""
        self.id = Ticket._next_id
        Ticket._next_id += 1
        Ticket._created += 1

    @classmethod
    def created(cls):
        """Повертає кількість створених квитків."""
        return cls._created

    def __repr__(self):
        return f"Ticket(id={self.id})"
