"""Задача 13.10 — міні-проєкт «Магазин».

Патерни:
    Factory   — ProductFactory (книга / електроніка з різним ПДВ)
    Observer  — Cart сповіщає слухачів про додавання та видалення
    Strategy  — DiscountStrategy (знижки)
    Decorator — GiftWrap (необов'язкове пакування поверх будь-якої знижки)
    Command   — AddToCart / RemoveFromCart та History з undo/redo
"""

from abc import ABC, abstractmethod


# ---- Товари та фабрика (Factory) --------------------------------------------
class Product:
    """Товар із назвою, ціною без ПДВ і ставкою ПДВ (змінюється в підкласах)."""

    VAT_RATE = 0.0

    def __init__(self, name, price):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._name = name
        self._price = price

    def price_with_vat(self):
        """Повертає ціну з ПДВ (до копійок)."""
        return round(self._price * (1 + self.VAT_RATE), 2)

    def __repr__(self):
        return f"{type(self).__name__}({self._name!r}, {self._price})"


class Book(Product):
    """Книга: ПДВ 9 %."""

    VAT_RATE = 0.09


class Electronics(Product):
    """Електроніка: ПДВ 20 %."""

    VAT_RATE = 0.20


class ProductFactory:
    """Фабрика товарів із реєстром видів (патерн Factory)."""

    def __init__(self):
        self._kinds = {"book": Book, "electronics": Electronics}

    def register(self, kind, product_class):
        """Додає новий вид товару без зміни фабрики."""
        if not (isinstance(product_class, type) and issubclass(product_class, Product)):
            raise TypeError("product_class має бути підкласом Product")
        key = kind.strip().lower()
        if key in self._kinds:
            raise ValueError(f"Вид {kind!r} уже зареєстрований")
        self._kinds[key] = product_class

    def create(self, kind, name, price):
        """Створює товар виду kind; невідомий вид — ValueError."""
        product_class = self._kinds.get(str(kind).strip().lower())
        if product_class is None:
            raise ValueError(f"Невідомий вид товару: {kind!r}")
        return product_class(name, price)


# ---- Знижки (Strategy + Decorator) ------------------------------------------
class DiscountStrategy(ABC):
    """Абстракція знижки: перетворює суму на суму до сплати."""

    @abstractmethod
    def apply(self, amount):
        """Повертає суму до сплати."""


class NoDiscount(DiscountStrategy):
    """Без знижки."""

    def apply(self, amount):
        return amount


class PercentDiscount(DiscountStrategy):
    """Знижка у відсотках (0..100)."""

    def __init__(self, percent):
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise TypeError("Відсоток має бути числом")
        if not 0 <= percent <= 100:
            raise ValueError("Відсоток має бути в межах 0..100")
        self._percent = percent

    def apply(self, amount):
        return round(amount * (1 - self._percent / 100), 2)


class FixedDiscount(DiscountStrategy):
    """Фіксована знижка (сума не опускається нижче нуля)."""

    def __init__(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Знижка має бути числом")
        if value < 0:
            raise ValueError("Знижка не може бути від'ємною")
        self._value = value

    def apply(self, amount):
        return round(max(0, amount - self._value), 2)


class GiftWrap(DiscountStrategy):
    """Декоратор: додає вартість пакування до суми, яку дала загорнута знижка.

    Для порожнього кошика (сума 0) пакування не нараховується.
    """

    def __init__(self, inner, fee=20):
        if not isinstance(inner, DiscountStrategy):
            raise TypeError("inner має бути DiscountStrategy")
        if isinstance(fee, bool) or not isinstance(fee, (int, float)) or fee < 0:
            raise ValueError("Вартість пакування має бути невід'ємним числом")
        self._inner = inner
        self._fee = fee

    def apply(self, amount):
        discounted = self._inner.apply(amount)
        if amount <= 0:
            return discounted
        return round(discounted + self._fee, 2)


# ---- Кошик (Observer) -------------------------------------------------------
class CartListener(ABC):
    """Абстракція слухача кошика."""

    @abstractmethod
    def on_event(self, event, product):
        """Отримує подію "added" або "removed" та товар."""


class CartLogger(CartListener):
    """Слухач, що записує всі події."""

    def __init__(self):
        self._events = []

    def on_event(self, event, product):
        self._events.append((event, product))

    def events(self):
        """Повертає кортеж подій (назва, товар)."""
        return tuple(self._events)


class Cart:
    """Кошик — суб'єкт патерну Observer; знижку підставляє стратегія."""

    def __init__(self, discount=None):
        self._items = []
        self._listeners = []
        self._discount = discount if discount is not None else NoDiscount()

    def attach(self, listener):
        """Підписує слухача."""
        if not isinstance(listener, CartListener):
            raise TypeError("listener має бути CartListener")
        if listener in self._listeners:
            raise ValueError("Слухач уже доданий")
        self._listeners.append(listener)

    def detach(self, listener):
        """Відписує слухача."""
        if listener not in self._listeners:
            raise ValueError("Такого слухача немає")
        self._listeners.remove(listener)

    def _notify(self, event, product):
        for listener in list(self._listeners):
            listener.on_event(event, product)

    def add(self, product, index=None):
        """Додає товар (у кінець або на позицію index) і повертає його позицію."""
        if not isinstance(product, Product):
            raise TypeError("Можна додавати лише Product")
        position = len(self._items) if index is None else index
        self._items.insert(position, product)
        self._notify("added", product)
        return position

    def remove(self, product):
        """Видаляє перше входження товару й повертає його колишню позицію."""
        if product not in self._items:
            raise ValueError("Такого товару в кошику немає")
        position = self._items.index(product)
        del self._items[position]
        self._notify("removed", product)
        return position

    def set_discount(self, strategy):
        """Змінює стратегію знижки."""
        if not isinstance(strategy, DiscountStrategy):
            raise TypeError("strategy має бути DiscountStrategy")
        self._discount = strategy

    def items(self):
        """Повертає кортеж товарів."""
        return tuple(self._items)

    def subtotal(self):
        """Сума з ПДВ до знижки."""
        return round(sum(p.price_with_vat() for p in self._items), 2)

    def total(self):
        """Сума до сплати після знижки (та пакування, якщо є)."""
        return round(self._discount.apply(self.subtotal()), 2)


# ---- Команди (Command) ------------------------------------------------------
class CartCommand(ABC):
    """Абстракція команди над кошиком."""

    @abstractmethod
    def execute(self, cart):
        """Виконує дію."""

    @abstractmethod
    def undo(self, cart):
        """Скасовує дію."""


class AddToCart(CartCommand):
    """Додати товар у кошик."""

    def __init__(self, product):
        self._product = product

    def execute(self, cart):
        cart.add(self._product)

    def undo(self, cart):
        cart.remove(self._product)


class RemoveFromCart(CartCommand):
    """Видалити товар із кошика (запам'ятовує позицію для undo)."""

    def __init__(self, product):
        self._product = product
        self._index = None

    def execute(self, cart):
        self._index = cart.remove(self._product)

    def undo(self, cart):
        cart.add(self._product, self._index)


class History:
    """Історія команд над кошиком з undo та redo."""

    def __init__(self, cart):
        self._cart = cart
        self._done = []
        self._undone = []

    def execute(self, command):
        """Виконує команду; невдала команда в історію не потрапляє."""
        command.execute(self._cart)
        self._done.append(command)
        self._undone.clear()

    def undo(self):
        """Скасовує останню команду; False, якщо нічого скасовувати."""
        if not self._done:
            return False
        command = self._done.pop()
        command.undo(self._cart)
        self._undone.append(command)
        return True

    def redo(self):
        """Повторює скасовану команду; False, якщо нічого повторювати."""
        if not self._undone:
            return False
        command = self._undone.pop()
        command.execute(self._cart)
        self._done.append(command)
        return True


def main():
    """Демонстрація всього сценарію та розширень."""
    factory = ProductFactory()
    book = factory.create("book", "Кобзар", 100)  # 109.0 з ПДВ 9 %
    phone = factory.create("electronics", "Телефон", 1000)  # 1200.0 з ПДВ 20 %

    cart = Cart()
    logger = CartLogger()
    cart.attach(logger)
    history = History(cart)
    history.execute(AddToCart(book))
    history.execute(AddToCart(phone))
    assert cart.subtotal() == 1309.0

    cart.set_discount(PercentDiscount(10))
    assert cart.total() == 1178.1
    cart.set_discount(GiftWrap(PercentDiscount(10), fee=30))  # декоратор поверх стратегії
    assert cart.total() == 1208.1

    history.execute(RemoveFromCart(book))
    history.undo()
    assert cart.items() == (book, phone)  # книга повернулась на своє місце
    print("13.10: сума =", cart.subtotal(), "до сплати =", cart.total())
    print("       події:", [event for event, _ in logger.events()])

    class Food(Product):  # новий вид і нова знижка — без змін наявного коду
        VAT_RATE = 0.07

    class HalfPrice(DiscountStrategy):
        def apply(self, amount):
            return round(amount / 2, 2)

    factory.register("food", Food)
    cart.add(factory.create("food", "Хліб", 100))
    cart.set_discount(HalfPrice())
    assert cart.total() == round(cart.subtotal() / 2, 2)


if __name__ == "__main__":
    main()
