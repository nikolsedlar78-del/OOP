"""Задача 12.1 — Information Expert.

Розрахунок робить той, хто має потрібні дані:
    Product    знає ціну        -> cost_of(qty)
    OrderLine  знає товар і qty -> subtotal()
    Order      знає рядки і %   -> total()
Окремого «калькулятора» немає, а ціна й кількість не віддаються назовні.
"""

from ._check import raises


class Product:
    """Товар з назвою та ціною.

    GRASP: Information Expert. Ціну знає лише Product, тому саме він
    обчислює вартість заданої кількості (cost_of). Геттер ціни не потрібен,
    тож інкапсуляція збережена.
    """

    def __init__(self, name, price):
        """Створює товар; ціна не може бути від'ємною."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._name = name
        self._price = price

    def cost_of(self, qty):
        """Повертає вартість qty одиниць цього товару."""
        return self._price * qty

    def __repr__(self):
        return f"Product({self._name!r}, {self._price})"


class OrderLine:
    """Рядок замовлення: товар і кількість.

    GRASP: Information Expert. Рядок єдиний знає, скільки одиниць якого
    товару замовлено, тож підсумок рядка (subtotal) рахує він.
    """

    def __init__(self, product, qty):
        """Створює рядок; qty — ціле число більше нуля."""
        if not isinstance(product, Product):
            raise TypeError("product має бути об'єктом Product")
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("Кількість має бути цілим числом")
        if qty <= 0:
            raise ValueError("Кількість має бути більшою за нуль")
        self._product = product
        self._qty = qty

    def subtotal(self):
        """Повертає вартість рядка без знижки."""
        return self._product.cost_of(self._qty)


class Order:
    """Замовлення: набір рядків і відсоток знижки.

    GRASP: Information Expert. Замовлення знає свої рядки та знижку, тому
    загальну суму (total) рахує воно, а не зовнішній код.
    """

    def __init__(self, discount_pct=0):
        """Створює порожнє замовлення; знижка в межах 0..100 %."""
        if isinstance(discount_pct, bool) or not isinstance(discount_pct, (int, float)):
            raise TypeError("Знижка має бути числом")
        if not 0 <= discount_pct <= 100:
            raise ValueError("Знижка має бути в межах 0..100")
        self._discount_pct = discount_pct
        self._lines = []

    def add_line(self, line):
        """Додає рядок замовлення."""
        if not isinstance(line, OrderLine):
            raise TypeError("line має бути об'єктом OrderLine")
        self._lines.append(line)

    def total(self):
        """Повертає суму всіх рядків зі знижкою (округлено до копійок)."""
        subtotal = sum(line.subtotal() for line in self._lines)
        return round(subtotal * (1 - self._discount_pct / 100), 2)


def main():
    """Демонстрація та перевірки."""
    milk, bread = Product("Молоко", 40), Product("Хліб", 25)
    line1, line2 = OrderLine(milk, 2), OrderLine(bread, 4)
    assert line1.subtotal() == 80  # 2 * 40
    order = Order(discount_pct=10)
    order.add_line(line1)
    order.add_line(line2)
    assert order.total() == 162.0  # (80 + 100) * 0.9
    assert Order().total() == 0  # порожнє замовлення
    assert raises(ValueError, Order, 150)  # некоректна знижка
    assert raises(ValueError, OrderLine, milk, 0)  # некоректна кількість
    print(f"12.1: рядок = {line1.subtotal()}, замовлення зі знижкою = {order.total()}")


if __name__ == "__main__":
    main()
