import pytest

from task_11_8 import (FakeNotifier, InMemoryRepository, InvalidOrderError,
                       LegacyOrderService, Notifier, Order, OrderService)


def test_legacy_is_untestable_without_infrastructure():
    with pytest.raises(ConnectionError):
        LegacyOrderService().place(Order(1, "a@b.c", 10))


def test_place_saves_and_notifies():
    repo, notifier = InMemoryRepository(), FakeNotifier()
    o = Order(1, "a@b.c", 10)
    OrderService(repo, notifier).place(o)
    assert repo.orders == [o]
    assert notifier.sent == [("a@b.c", "Замовлення 1 прийнято")]


@pytest.mark.parametrize("total", [0, -5])
def test_invalid_order_nothing_happens(total):
    repo, notifier = InMemoryRepository(), FakeNotifier()
    with pytest.raises(InvalidOrderError):
        OrderService(repo, notifier).place(Order(2, "a@b.c", total))
    assert repo.orders == [] and notifier.sent == []


def test_new_notifier_without_changing_service():
    class Sms(Notifier):
        def __init__(self):
            self.log = []

        def send(self, to, text):
            self.log.append(f"sms:{to}")

    sms = Sms()
    OrderService(InMemoryRepository(), sms).place(Order(3, "x@y.z", 1))
    assert sms.log == ["sms:x@y.z"]


def test_repo_failure_prevents_notification():
    class Broken(InMemoryRepository):
        def save(self, order):
            raise RuntimeError("db down")

    notifier = FakeNotifier()
    with pytest.raises(RuntimeError):
        OrderService(Broken(), notifier).place(Order(4, "a@b.c", 5))
    assert notifier.sent == []
