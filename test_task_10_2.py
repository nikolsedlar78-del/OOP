import pytest
from dataclasses import FrozenInstanceError

from task_10_2 import Money


def test_add_returns_new_object():
    a, b = Money(10), Money(5)
    c = a.add(b)
    assert c == Money(15) and c is not a and a == Money(10)


def test_zero_boundary_ok():
    assert Money(0).add(Money(0)) == Money(0)


@pytest.mark.parametrize("args", [(-1,), ("5",), (True,), (1, ""), (1, 5)])
def test_validation_errors(args):
    with pytest.raises((ValueError, TypeError)):
        Money(*args)


def test_currency_mismatch():
    with pytest.raises(ValueError):
        Money(1, "UAH").add(Money(1, "USD"))


def test_hashable_in_set_and_dict():
    assert len({Money(1), Money(1), Money(2)}) == 2
    d = {Money(5, "USD"): "ok"}
    assert d[Money(5, "USD")] == "ok"


def test_frozen_cannot_modify():
    m = Money(1)
    with pytest.raises(FrozenInstanceError):
        m.amount = 2
