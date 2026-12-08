import pytest

from oop_tasks2 import Pizza


def test_defaults():
    p = Pizza()
    assert p.size == 30
    assert p.toppings == []
    assert p.price() == Pizza.BASE_PRICES[30]


def test_price_adds_10_per_topping():
    p = Pizza(30).add("сир").add("гриби")
    assert p.price() == Pizza.BASE_PRICES[30] + 20


def test_add_returns_self_for_chaining():
    p = Pizza()
    assert p.add("сир") is p
    assert p.add("шинка").add("олива") is p
    assert p.toppings == ["сир", "шинка", "олива"]


def test_two_objects_do_not_share_toppings():
    a, b = Pizza(), Pizza()
    a.add("сир")
    assert b.toppings == []
    assert b.price() == Pizza.BASE_PRICES[30]


def test_constructor_copies_toppings_list():
    source = ["сир"]
    p = Pizza(toppings=source)
    source.append("гриби")
    assert p.toppings == ["сир"]


def test_price_depends_on_size():
    assert Pizza(25).price() < Pizza(30).price() < Pizza(40).price()


@pytest.mark.parametrize("bad", [0, 28, -30, "30", None, True])
def test_invalid_size(bad):
    with pytest.raises(ValueError):
        Pizza(bad)


@pytest.mark.parametrize("bad", ["", "  ", None, 5])
def test_invalid_topping(bad):
    with pytest.raises(ValueError):
        Pizza().add(bad)
