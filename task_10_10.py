"""Задача 10.10: склад на основі MutableMapping."""
from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Відображення sku → кількість (невід'ємне ціле).

    Достатньо реалізувати 5 абстрактних методів; get, pop, update, items,
    keys, values, setdefault, == тощо надаються базовим класом.
    """

    def __init__(self, *args, **kwargs):
        self._data = {}
        self.update(*args, **kwargs)

    def __getitem__(self, sku):
        return self._data[sku]

    def __setitem__(self, sku, qty):
        """Записує кількість; TypeError для не-int, ValueError для від'ємних."""
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("кількість має бути цілим числом")
        if qty < 0:
            raise ValueError("кількість не може бути від'ємною")
        self._data[sku] = qty

    def __delitem__(self, sku):
        del self._data[sku]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return f"Inventory({self._data!r})"

    def total(self):
        """Загальна кількість одиниць на складі."""
        return sum(self._data.values())
