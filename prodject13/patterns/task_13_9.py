"""Задача 13.9 — патерн State."""

from abc import ABC


class InvalidTransition(Exception):
    """Недопустимий перехід між станами замовлення."""


class OrderState(ABC):
    """Абстракція стану: за замовчуванням усі переходи заборонені.

    Конкретний стан перевизначає лише ті дії, які в ньому дозволені, і сам
    вирішує, у який стан перейти далі.
    """

    name = "?"

    def pay(self, order):
        self._deny("pay")

    def ship(self, order):
        self._deny("ship")

    def deliver(self, order):
        self._deny("deliver")

    def cancel(self, order):
        self._deny("cancel")

    def _deny(self, action):
        raise InvalidTransition(f"Дія '{action}' неможлива у стані {self.name}")


class NewState(OrderState):
    """Нове замовлення: можна оплатити або скасувати."""

    name = "New"

    def pay(self, order):
        order._set_state(PaidState())

    def cancel(self, order):
        order._set_state(CancelledState())


class PaidState(OrderState):
    """Оплачене: можна відправити або скасувати."""

    name = "Paid"

    def ship(self, order):
        order._set_state(ShippedState())

    def cancel(self, order):
        order._set_state(CancelledState())


class ShippedState(OrderState):
    """Відправлене: лише доставити (скасувати вже не можна)."""

    name = "Shipped"

    def deliver(self, order):
        order._set_state(DeliveredState())


class DeliveredState(OrderState):
    """Доставлене: кінцевий стан."""

    name = "Delivered"


class CancelledState(OrderState):
    """Скасоване: кінцевий стан."""

    name = "Cancelled"


class Order:
    """Замовлення (контекст патерну State).

    Не містить умов if/elif за станом: кожну дію делегує поточному об'єкту
    стану. Початковий стан можна передати в конструктор, тож нові стани
    додаються без зміни Order.
    """

    def __init__(self, state=None):
        if state is not None and not isinstance(state, OrderState):
            raise TypeError("state має бути OrderState")
        self._state = state if state is not None else NewState()

    def _set_state(self, state):
        """Змінює стан (викликається лише самими станами)."""
        self._state = state

    def state_name(self):
        """Повертає назву поточного стану."""
        return self._state.name

    def pay(self):
        self._state.pay(self)

    def ship(self):
        self._state.ship(self)

    def deliver(self):
        self._state.deliver(self)

    def cancel(self):
        self._state.cancel(self)


def main():
    """Демонстрація, зокрема новий стан без зміни наявних класів."""
    order = Order()
    for step in (order.pay, order.ship, order.deliver):
        step()
        print("13.9:", order.state_name())
    try:
        order.cancel()
    except InvalidTransition as error:
        print("      ", error)

    class OnHoldState(OrderState):  # новий стан — лише новий клас
        name = "OnHold"

        def pay(self, order):
            order._set_state(PaidState())

        def cancel(self, order):
            order._set_state(CancelledState())

    held = Order(OnHoldState())
    held.pay()
    assert held.state_name() == "Paid"


if __name__ == "__main__":
    main()
