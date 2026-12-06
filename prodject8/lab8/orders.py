"""Задача 8.5: Order і OrderLine."""
from dataclasses import dataclass

from .validation import require_str, require_number, require_int


@dataclass(frozen=True)
class Product:
    """Товар (незмінний). Існує незалежно від замовлень (агрегація)."""

    name: str
    price: float

    def __post_init__(self):
        require_str(self.name, "name")
        require_number(self.price, "price", minimum=0)


@dataclass(frozen=True)
class OrderLine:
    """Рядок замовлення (незмінний): товар і кількість."""

    product: Product
    qty: int

    def __post_init__(self):
        if not isinstance(self.product, Product):
            raise TypeError("product must be a Product")
        require_int(self.qty, "qty", minimum=1)

    def subtotal(self):
        return self.product.price * self.qty


class Order:
    """Замовлення.

    Зв'язок: КОМПОЗИЦІЯ з OrderLine — рядки створює сам Order, назовні
    віддаються лише незмінні копії (кортеж). Product лише агрегується.
    """

    def __init__(self):
        self._lines = {}

    def add(self, product, qty=1):
        """Додає товар; однакові товари об'єднуються в один рядок."""
        if not isinstance(product, Product):
            raise TypeError("product must be a Product")
        old = self._lines.get(product)
        total_qty = qty if old is None else old.qty + require_int(qty, "qty", minimum=1)
        self._lines[product] = OrderLine(product, total_qty)

    def lines(self):
        """Рядки замовлення (кортеж, лише для читання)."""
        return tuple(self._lines.values())

    def total(self):
        return sum(line.subtotal() for line in self._lines.values())

    def __len__(self):
        return len(self._lines)
