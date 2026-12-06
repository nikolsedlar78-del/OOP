"""Задача 6.4: платіжні методи Card, PayPal, Crypto; cheapest. Суми в гривнях."""
from .validation import require_number


class PaymentMethod:
    """Платіжний метод. Нащадки задають комісію через _fee()."""

    def _fee(self, amount):
        raise NotImplementedError("subclasses must implement _fee()")

    def pay(self, amount):
        """Повертає (списано, комісія); списано = сума + комісія."""
        amount = require_number(amount, "amount", positive=True)
        fee = round(self._fee(amount), 2)
        return round(amount + fee, 2), fee


class Card(PaymentMethod):
    """Банківська картка: комісія 1.5 %."""

    RATE = 0.015

    def _fee(self, amount):
        return amount * self.RATE


class PayPal(PaymentMethod):
    """PayPal: комісія 3 % + 5 грн."""

    RATE = 0.03
    FIXED = 5

    def _fee(self, amount):
        return amount * self.RATE + self.FIXED


class Crypto(PaymentMethod):
    """Криптовалюта: комісія 0.5 %."""

    RATE = 0.005

    def _fee(self, amount):
        return amount * self.RATE


def cheapest(methods, amount):
    """Метод із найменшою комісією для суми amount (при рівності — перший)."""
    methods = list(methods)
    if not methods:
        raise ValueError("no payment methods given")
    return min(methods, key=lambda m: m.pay(amount)[1])
