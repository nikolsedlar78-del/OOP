"""Задача 2.9 — клас Pizza."""


class Pizza:
    """Піца із розміром та списком добавок."""

    BASE_PRICES = {25: 120, 30: 150, 35: 180, 40: 220}
    TOPPING_PRICE = 10

    def __init__(self, size=30, toppings=None):
        """Створює піцу. ``toppings=None`` дає новий порожній список для кожного об'єкта."""
        if size not in self.BASE_PRICES:
            raise ValueError(f"Розмір має бути одним із {sorted(self.BASE_PRICES)}")
        self.size = size
        self.toppings = []
        for topping in toppings or []:
            self._check_topping(topping)
            self.toppings.append(topping)

    @staticmethod
    def _check_topping(topping):
        if not isinstance(topping, str):
            raise TypeError("Добавка має бути рядком")
        if not topping.strip():
            raise ValueError("Добавка не може бути порожньою")

    def add(self, topping):
        """Додає добавку і повертає ``self`` (для ланцюжка викликів)."""
        self._check_topping(topping)
        self.toppings.append(topping.strip())
        return self

    def price(self):
        """Ціна = базова за розмір + 10 за кожну добавку."""
        return self.BASE_PRICES[self.size] + self.TOPPING_PRICE * len(self.toppings)

    def __repr__(self):
        return f"Pizza(size={self.size}, toppings={self.toppings})"
