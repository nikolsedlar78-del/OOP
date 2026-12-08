"""Задача 11.8 (D): інверсія залежностей у OrderService."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    """Замовлення."""

    id: int
    email: str
    total: float


# ---------- ПОГАНИЙ КОД: залежності створюються всередині ----------
class MySqlRepository:
    def save(self, order):
        raise ConnectionError("MySQL недоступний")


class SmtpEmailer:
    def send(self, to, text):
        raise ConnectionError("SMTP недоступний")


class LegacyOrderService:
    def __init__(self):
        self.repo = MySqlRepository()      # жорстка залежність
        self.emailer = SmtpEmailer()       # жорстка залежність

    def place(self, order):
        self.repo.save(order)
        self.emailer.send(order.email, f"Замовлення {order.id} прийнято")


# ---------- ПІСЛЯ РЕФАКТОРИНГУ ----------
class InvalidOrderError(ValueError):
    """Некоректне замовлення (атрибут: order)."""

    def __init__(self, order):
        self.order = order
        super().__init__(f"некоректне замовлення {order.id}")


class OrderRepository(ABC):
    """Абстракція сховища замовлень."""

    @abstractmethod
    def save(self, order):
        """Зберігає замовлення."""


class Notifier(ABC):
    """Абстракція сповіщувача."""

    @abstractmethod
    def send(self, to, text):
        """Надсилає повідомлення."""


class OrderService:
    """Залежить лише від абстракцій; залежності передаються ззовні."""

    def __init__(self, repo: OrderRepository, notifier: Notifier):
        self._repo = repo
        self._notifier = notifier

    def place(self, order):
        """Перевіряє, зберігає й сповіщає."""
        if order.total <= 0:
            raise InvalidOrderError(order)
        self._repo.save(order)
        self._notifier.send(order.email, f"Замовлення {order.id} прийнято")


class InMemoryRepository(OrderRepository):
    """Фейкове сховище для тестів."""

    def __init__(self):
        self.orders = []

    def save(self, order):
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Фейковий сповіщувач: запам'ятовує повідомлення."""

    def __init__(self):
        self.sent = []

    def send(self, to, text):
        self.sent.append((to, text))
