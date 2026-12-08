"""Задача 12.9 — Protected Variations."""

from abc import ABC, abstractmethod

from ._check import raises


class RateProvider(ABC):
    """Інтерфейс джерела курсів валют: стабільна «межа» навколо змінної частини."""

    @abstractmethod
    def rate(self, source, target):
        """Повертає, скільки одиниць target дає одна одиниця source."""


class FixedRates(RateProvider):
    """Фіксовані курси; значення задані в гривнях за одну одиницю валюти."""

    def __init__(self, rates_in_uah):
        self._rates = dict(rates_in_uah)

    def rate(self, source, target):
        if source not in self._rates or target not in self._rates:
            raise ValueError(f"Невідома валюта: {source} або {target}")
        return self._rates[source] / self._rates[target]


class CachedRates(RateProvider):
    """Обгортка з кешем, що рахує звернення до справжнього джерела."""

    def __init__(self, source):
        if not isinstance(source, RateProvider):
            raise TypeError("source має бути RateProvider")
        self._source = source
        self._cache = {}
        self._source_calls = 0

    def rate(self, source, target):
        key = (source, target)
        if key not in self._cache:
            self._cache[key] = self._source.rate(source, target)
            self._source_calls += 1
        return self._cache[key]

    def source_calls(self):
        """Повертає, скільки разів довелося звернутися до джерела."""
        return self._source_calls


class Money:
    """Сума в певній валюті.

    GRASP: Protected Variations. Money залежить лише від інтерфейсу
    RateProvider. Нова реалізація (API банку, кеш, тестова заглушка)
    не змінює ні Money, ні клієнтський код.
    """

    def __init__(self, amount, currency):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Сума має бути числом")
        if amount < 0:
            raise ValueError("Сума не може бути від'ємною")
        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("Валюта має бути непорожнім рядком")
        self._amount = amount
        self._currency = currency.upper()

    def convert(self, to, provider):
        """Повертає нову суму Money в валюті to за курсом provider."""
        if not isinstance(provider, RateProvider):
            raise TypeError("provider має бути RateProvider")
        rate = provider.rate(self._currency, to.upper())
        return Money(round(self._amount * rate, 2), to)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self._amount, self._currency) == (other._amount, other._currency)

    def __hash__(self):
        return hash((self._amount, self._currency))

    def __repr__(self):
        return f"Money({self._amount}, {self._currency!r})"


def price_in_uah(price, provider):
    """Клієнтський код: однаковий для будь-якого RateProvider."""
    return price.convert("UAH", provider)


def main():
    """Демонстрація та перевірки."""
    fixed = FixedRates({"UAH": 1, "USD": 41.0, "EUR": 45.0})
    cached = CachedRates(fixed)
    price = Money(100, "USD")
    assert price_in_uah(price, fixed) == Money(4100.0, "UAH")
    assert price_in_uah(price, cached) == Money(4100.0, "UAH")  # той самий клієнтський код
    price_in_uah(price, cached)
    price_in_uah(price, cached)
    assert cached.source_calls() == 1  # кеш: до джерела звернулися один раз
    assert raises(ValueError, Money(1, "USD").convert, "XYZ", fixed)  # невідома валюта
    assert raises(TypeError, price.convert, "UAH", object())  # не RateProvider
    print(f"12.9: {price} -> {price_in_uah(price, cached)}, звернень до джерела: {cached.source_calls()}")


if __name__ == "__main__":
    main()
