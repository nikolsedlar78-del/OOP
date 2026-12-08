"""Задача 10.3: кошик на dataclass з default_factory."""
from dataclasses import dataclass, field


@dataclass
class Item:
    """Позиція кошика."""

    name: str
    price: float
    qty: int


@dataclass
class Cart:
    """Кошик; кожен екземпляр має власний список позицій."""

    items: list = field(default_factory=list)

    def add(self, name, price, qty=1):
        """Додає позицію (price >= 0, qty — додатне ціле)."""
        if price < 0:
            raise ValueError("ціна не може бути від'ємною")
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("кількість має бути додатним цілим")
        self.items.append(Item(name, price, qty))

    def total(self):
        """Загальна вартість кошика."""
        return sum(i.price * i.qty for i in self.items)
