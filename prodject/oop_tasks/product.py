"""Задача 1.8 — клас Product."""


class Product:
    """Товар із назвою, ціною та знижкою у відсотках.

    Атрибути:
        name (str): назва.
        price (float): ціна за одиницю (>= 0).
        discount (float): знижка у відсотках, 0..100 (за замовчуванням 0).

    Методи:
        final_price(): ціна за одиницю з урахуванням знижки.
        set_discount(p): встановити знижку p (0..100).
        total(qty): вартість qty одиниць товару зі знижкою.
    """

    def __init__(self, name, price, discount=0):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.name = name
        self.price = price
        self.discount = 0
        self.set_discount(discount)

    def final_price(self):
        """Повертає ціну за одиницю з урахуванням знижки (до копійок)."""
        return round(self.price * (1 - self.discount / 100), 2)

    def set_discount(self, p):
        """Встановлює знижку p у відсотках (від 0 до 100)."""
        if isinstance(p, bool) or not isinstance(p, (int, float)):
            raise TypeError("Знижка має бути числом")
        if not 0 <= p <= 100:
            raise ValueError("Знижка має бути в межах 0..100")
        self.discount = p

    def total(self, qty):
        """Повертає вартість qty одиниць товару з урахуванням знижки."""
        if isinstance(qty, bool) or not isinstance(qty, int):
            raise TypeError("Кількість має бути цілим числом")
        if qty < 0:
            raise ValueError("Кількість не може бути від'ємною")
        return round(self.final_price() * qty, 2)

    def __repr__(self):
        return f"Product({self.name!r}, {self.price}, discount={self.discount})"
