import pytest
from lab8.orders import Order, OrderLine, Product

APPLE = Product("apple", 2.5)
PEAR = Product("pear", 4.0)


def test_add_and_total():
    o = Order()
    o.add(APPLE, 2)
    o.add(PEAR, 1)
    assert o.total() == pytest.approx(9.0)


def test_same_products_are_merged():
    o = Order()
    o.add(APPLE, 2)
    o.add(APPLE, 3)
    assert len(o) == 1 and o.lines()[0].qty == 5


def test_same_name_different_price_not_merged():
    o = Order()
    o.add(Product("apple", 2.5), 1)
    o.add(Product("apple", 3.0), 1)
    assert len(o) == 2


def test_default_quantity_is_one():
    o = Order()
    o.add(APPLE)
    assert o.lines()[0].qty == 1


def test_empty_order_boundary():
    o = Order()
    assert o.total() == 0 and o.lines() == () and len(o) == 0


def test_lines_returns_read_only_tuple():
    o = Order()
    o.add(APPLE, 1)
    lines = o.lines()
    assert isinstance(lines, tuple)
    with pytest.raises(AttributeError):
        lines.append(OrderLine(PEAR, 1))


def test_line_cannot_be_modified():
    o = Order()
    o.add(APPLE, 1)
    with pytest.raises(AttributeError):
        o.lines()[0].qty = 100
    assert o.total() == pytest.approx(2.5)


def test_snapshot_is_not_affected_by_later_adds():
    o = Order()
    o.add(APPLE, 1)
    snap = o.lines()
    o.add(APPLE, 1)
    assert snap[0].qty == 1 and o.lines()[0].qty == 2


def test_order_creates_its_own_lines():
    o = Order()
    o.add(APPLE, 2)
    assert isinstance(o.lines()[0], OrderLine) and o.lines()[0].product is APPLE


def test_order_line_subtotal():
    assert OrderLine(PEAR, 3).subtotal() == pytest.approx(12.0)


def test_free_product_boundary():
    o = Order()
    o.add(Product("gift", 0), 5)
    assert o.total() == 0


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2", None, True])
def test_invalid_quantity(qty):
    o = Order()
    with pytest.raises(ValueError):
        o.add(APPLE, qty)
    assert len(o) == 0


def test_invalid_quantity_on_merge_keeps_state():
    o = Order()
    o.add(APPLE, 2)
    with pytest.raises(ValueError):
        o.add(APPLE, 0)
    assert o.lines()[0].qty == 2


def test_invalid_product():
    with pytest.raises(TypeError):
        Order().add("apple", 1)
    with pytest.raises(ValueError):
        Product("", 1)
    with pytest.raises(ValueError):
        Product("x", -1)
