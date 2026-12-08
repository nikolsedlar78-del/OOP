"""Задача 10.2: незмінний Money."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Грошова сума (незмінна, хешована).

    Валідація: amount — невід'ємне число, currency — непорожній рядок.
    """

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        """Перевіряє коректність полів."""
        if isinstance(self.amount, bool) or not isinstance(self.amount, (int, float)):
            raise TypeError("amount має бути числом")
        if self.amount < 0:
            raise ValueError("amount не може бути від'ємним")
        if not isinstance(self.currency, str) or not self.currency.strip():
            raise ValueError("currency має бути непорожнім рядком")

    def add(self, other):
        """Повертає НОВИЙ Money із сумою; валюти мають збігатися."""
        if self.currency != other.currency:
            raise ValueError("різні валюти")
        return Money(self.amount + other.amount, self.currency)
