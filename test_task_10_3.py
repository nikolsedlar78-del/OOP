import pytest
from dataclasses import dataclass

from task_10_3 import Cart


def test_total():
    c = Cart()
    c.add("a", 10, 2)
    c.add("b", 5.5)
    assert c.total() == 25.5


def test_empty_cart_total_zero():
    assert Cart().total() == 0


def test_carts_do_not_share_list():
    a, b = Cart(), Cart()
    a.add("x", 1, 1)
    assert b.items == [] and a.items is not b.items


def test_mutable_default_forbidden():
    with pytest.raises(ValueError):
        @dataclass
        class Bad:
            items: list = []


@pytest.mark.parametrize("price,qty", [(-1, 1), (1, 0), (1, -2), (1, 1.5)])
def test_invalid_add(price, qty):
    with pytest.raises(ValueError):
        Cart().add("x", price, qty)
