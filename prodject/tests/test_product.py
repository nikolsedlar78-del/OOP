import pytest

from oop_tasks import Product


def test_default_discount_is_zero():
    p = Product("Хліб", 30)
    assert p.discount == 0
    assert p.final_price() == 30


def test_final_price_with_discount():
    assert Product("Молоко", 100, 25).final_price() == 75


def test_set_discount_and_total():
    p = Product("Сир", 200)
    p.set_discount(10)
    assert p.final_price() == 180
    assert p.total(3) == 540


def test_discount_boundaries():
    p = Product("Чай", 50)
    p.set_discount(0)
    assert p.final_price() == 50
    p.set_discount(100)
    assert p.final_price() == 0


@pytest.mark.parametrize("bad", [-1, 101])
def test_discount_out_of_range(bad):
    p = Product("Чай", 50)
    with pytest.raises(ValueError):
        p.set_discount(bad)
    assert p.discount == 0  # стара знижка не змінилась


def test_invalid_discount_in_constructor():
    with pytest.raises(ValueError):
        Product("Чай", 50, 150)


def test_total_zero_quantity():
    assert Product("Чай", 50).total(0) == 0


def test_total_invalid_quantity():
    p = Product("Чай", 50)
    with pytest.raises(ValueError):
        p.total(-1)
    with pytest.raises(TypeError):
        p.total(1.5)


def test_invalid_price_and_name():
    with pytest.raises(ValueError):
        Product("Чай", -5)
    with pytest.raises(TypeError):
        Product("Чай", "50")
    with pytest.raises(ValueError):
        Product("", 10)


def test_objects_are_independent():
    a, b = Product("А", 100), Product("Б", 100)
    a.set_discount(50)
    assert b.final_price() == 100
