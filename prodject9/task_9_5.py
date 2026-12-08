"""Задача 9.5: транзакції з відкатом."""
import copy


class Database:
    """Проста «база даних» на основі словника."""

    def __init__(self, data=None):
        self.data = dict(data or {})


class Transaction:
    """Менеджер контексту: при винятку в `with` відкочує зміни.

    Виняток не гаситься — він піднімається далі.
    """

    def __init__(self, db):
        self.db = db
        self._snapshot = None

    def __enter__(self):
        """Робить знімок стану бази."""
        self._snapshot = copy.deepcopy(self.db.data)
        return self.db

    def __exit__(self, exc_type, exc, tb):
        """Відкочує зміни, якщо був виняток; повертає False (не гасить)."""
        if exc_type is not None:
            self.db.data.clear()
            self.db.data.update(self._snapshot)
        self._snapshot = None
        return False
