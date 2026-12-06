"""Задача 5.5: Account -> SavingsAccount, CheckingAccount."""
from .validation import require_number


class InsufficientFundsError(ValueError):
    """Недостатньо коштів для зняття."""


class Account:
    """Рахунок з балансом. Знімати можна не більше за баланс."""

    def __init__(self, balance=0):
        self._balance = require_number(balance, "balance", minimum=0)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += require_number(amount, "amount", positive=True)

    def withdraw(self, amount):
        amount = require_number(amount, "amount", positive=True)
        if amount > self._balance:
            raise InsufficientFundsError("not enough funds")
        self._balance -= amount


class SavingsAccount(Account):
    """Накопичувальний рахунок: відсоткова ставка rate (0..1)."""

    def __init__(self, balance=0, rate=0.05):
        super().__init__(balance)
        self.rate = require_number(rate, "rate", minimum=0)
        if self.rate > 1:
            raise ValueError("rate must be <= 1")

    def add_interest(self):
        """Нараховує відсоток і повертає суму нарахування."""
        interest = self._balance * self.rate
        self._balance += interest
        return interest


class CheckingAccount(Account):
    """Поточний рахунок з лімітом овердрафту."""

    def __init__(self, balance=0, overdraft_limit=0):
        super().__init__(balance)
        self.overdraft_limit = require_number(overdraft_limit, "overdraft_limit", minimum=0)

    def withdraw(self, amount):
        amount = require_number(amount, "amount", positive=True)
        if amount <= self._balance:
            super().withdraw(amount)
        elif amount <= self._balance + self.overdraft_limit:
            self._balance -= amount  # баланс стає від'ємним у межах ліміту
        else:
            raise InsufficientFundsError("overdraft limit exceeded")
