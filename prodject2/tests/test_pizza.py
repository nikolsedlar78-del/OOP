import pytest

from oop_tasks import Pizza


def test_defaults():
    p = Pizza()
    assert p.size == 30
    assert p.toppings == []
    assert p.price() == 150


def test_add_returns_self():
    p = Pizza()
    assert p.add("сир") is p


def test_chaining_and_price():
    p = Pizza(35).add("сир").add("гриби").add("шинка")
    assert p.toppings == ["сир", "гриби", "шинка"]
    assert p.price() == 180 + 30


def test_toppings_not_shared():
    a, b = Pizza(), Pizza()
    a.add("сир")
    assert b.toppings == []
    assert a.toppings is not b.toppings


def test_constructor_copies_given_list():
    base = ["сир"]
    p = Pizza(30, base)
    p.add("гриби")
    assert base == ["сир"]
    assert p.price() == 150 + 20


def test_all_sizes_base_price():
    assert [Pizza(s).price() for s in (25, 30, 35, 40)] == [120, 150, 180, 220]


def test_invalid_size():
    with pytest.raises(ValueError):
        Pizza(50)
    with pytest.raises(ValueError):
        Pizza(0)


def test_invalid_topping():
    with pytest.raises(ValueError):
        Pizza().add("  ")
    with pytest.raises(TypeError):
        Pizza().add(5)
    with pytest.raises(TypeError):
        Pizza(30, [1])


def test_price_with_no_toppings_is_base_only():
    assert Pizza(40).price() == 220
