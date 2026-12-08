"""Задача 9.1: ієрархія BankError та клас Account."""


class BankError(Exception):
    """Спільний базовий виняток для всіх банківських помилок."""


class InsufficientFundsError(BankError):
    """Недостатньо коштів на рахунку.

    Атрибути:
        balance: поточний баланс.
        needed: сума, яку намагалися зняти.
    """

    def __init__(self, balance, needed):
        self.balance = balance
        self.needed = needed
        super().__init__(f"Недостатньо коштів: баланс {balance}, потрібно {needed}")


class AccountClosedError(BankError):
    """Операція над закритим рахунком."""

    def __init__(self, message="Рахунок закрито"):
        self.message = message
        super().__init__(message)


class Account:
    """Банківський рахунок з поповненням, зняттям і закриттям."""

    def __init__(self, balance=0):
        """Створює відкритий рахунок з початковим балансом (>= 0)."""
        if balance < 0:
            raise ValueError("початковий баланс не може бути від'ємним")
        self.balance = balance
        self.closed = False

    def _check_open(self):
        """Кидає AccountClosedError, якщо рахунок закрито."""
        if self.closed:
            raise AccountClosedError()

    def deposit(self, amount):
        """Поповнює рахунок на додатну суму."""
        self._check_open()
        if amount <= 0:
            raise ValueError("сума має бути додатною")
        self.balance += amount

    def withdraw(self, amount):
        """Знімає кошти; кидає InsufficientFundsError, якщо їх не вистачає."""
        self._check_open()
        if amount <= 0:
            raise ValueError("сума має бути додатною")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount

    def close(self):
        """Закриває рахунок (повторне закриття — помилка)."""
        self._check_open()
        self.closed = True
