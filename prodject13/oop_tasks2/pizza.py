"""Задача 2.9 — клас Pizza."""


class Pizza:
    """Піца заданого розміру з добавками.

    Атрибут класу:
        BASE_PRICES (dict): базова ціна за розмір (см -> грн).
        TOPPING_PRICE (int): ціна однієї добавки (10 грн).

    Атрибути екземпляра:
        size (int): розмір у см (25, 30, 35 або 40), за замовчуванням 30.
        toppings (list[str]): добавки; у кожного об'єкта власний список.

    Методи:
        add(topping): додати добавку, повертає self (для ланцюжка викликів).
        price(): базова ціна за розмір + 10 за кожну добавку.
    """

    BASE_PRICES = {25: 100, 30: 130, 35: 160, 40: 190}
    TOPPING_PRICE = 10

    def __init__(self, size=30, toppings=None):
        """Створює піцу. toppings копіюється, тож об'єкти не ділять список."""
        if isinstance(size, bool) or size not in Pizza.BASE_PRICES:
            sizes = ", ".join(str(s) for s in Pizza.BASE_PRICES)
            raise ValueError(f"Розмір має бути одним із: {sizes}")
        self.size = size
        self.toppings = []
        for topping in toppings or []:
            self.add(topping)

    def add(self, topping):
        """Додає добавку і повертає self, щоб викликати методи ланцюжком."""
        if not isinstance(topping, str) or not topping.strip():
            raise ValueError("Добавка має бути непорожнім рядком")
        self.toppings.append(topping.strip())
        return self

    def price(self):
        """Повертає ціну: базова за розмір + 10 за кожну добавку."""
        return Pizza.BASE_PRICES[self.size] + Pizza.TOPPING_PRICE * len(self.toppings)

    def __repr__(self):
        return f"Pizza({self.size}, {self.toppings})"
