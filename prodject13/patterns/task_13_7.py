"""Задача 13.7 — патерн Observer."""

from abc import ABC, abstractmethod


class Observer(ABC):
    """Абстракція підписника: Stock знає лише цей інтерфейс."""

    @abstractmethod
    def update(self, symbol, old_price, new_price):
        """Викликається суб'єктом при зміні ціни."""


class Stock:
    """Акція — суб'єкт патерну Observer.

    Підписників додають і прибирають через attach/detach. Зміна ціни
    (stock.price = ...) сповіщає всіх; якщо ціна не змінилася, сповіщення
    немає. Stock не знає, що саме роблять підписники.
    """

    def __init__(self, symbol, price):
        if not isinstance(symbol, str) or not symbol.strip():
            raise ValueError("Символ має бути непорожнім рядком")
        self._symbol = symbol
        self._price = self._check_price(price)
        self._observers = []

    @staticmethod
    def _check_price(price):
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        return price

    @property
    def symbol(self):
        """Символ акції."""
        return self._symbol

    @property
    def price(self):
        """Поточна ціна."""
        return self._price

    @price.setter
    def price(self, new_price):
        new_price = self._check_price(new_price)
        old_price, self._price = self._price, new_price
        if new_price != old_price:
            for observer in list(self._observers):  # копія: підписник може відписатися
                observer.update(self._symbol, old_price, new_price)

    def attach(self, observer):
        """Підписує observer; повторна підписка — ValueError."""
        if not isinstance(observer, Observer):
            raise TypeError("observer має бути Observer")
        if observer in self._observers:
            raise ValueError("Підписник уже доданий")
        self._observers.append(observer)

    def detach(self, observer):
        """Відписує observer; якщо його немає — ValueError."""
        if observer not in self._observers:
            raise ValueError("Такого підписника немає")
        self._observers.remove(observer)


class PriceLogger(Observer):
    """Підписник, що веде історію змін ціни."""

    def __init__(self):
        self._history = []

    def update(self, symbol, old_price, new_price):
        self._history.append((symbol, old_price, new_price))

    def history(self):
        """Повертає кортеж записів (символ, стара ціна, нова ціна)."""
        return tuple(self._history)


class AlertObserver(Observer):
    """Підписник, що фіксує сповіщення, коли ціна перевищує поріг (строго більше)."""

    def __init__(self, threshold):
        if isinstance(threshold, bool) or not isinstance(threshold, (int, float)):
            raise TypeError("Поріг має бути числом")
        self._threshold = threshold
        self._alerts = []

    def update(self, symbol, old_price, new_price):
        if new_price > self._threshold:
            self._alerts.append(f"{symbol}: {new_price} > {self._threshold}")

    def alerts(self):
        """Повертає кортеж текстів сповіщень."""
        return tuple(self._alerts)


def main():
    """Демонстрація, зокрема новий підписник без зміни Stock."""
    stock = Stock("AAPL", 100)
    logger, alert = PriceLogger(), AlertObserver(120)
    stock.attach(logger)
    stock.attach(alert)
    stock.price = 110
    stock.price = 125
    print("13.7:", logger.history(), alert.alerts())

    class UpDownCounter(Observer):  # новий підписник — лише новий клас
        def __init__(self):
            self.ups = self.downs = 0

        def update(self, symbol, old_price, new_price):
            if new_price > old_price:
                self.ups += 1
            else:
                self.downs += 1

    counter = UpDownCounter()
    stock.attach(counter)
    stock.price = 130
    stock.price = 90
    stock.detach(alert)
    assert (counter.ups, counter.downs) == (1, 1)


if __name__ == "__main__":
    main()
