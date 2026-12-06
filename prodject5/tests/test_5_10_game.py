import pytest
from lab5.game import Item, Weapon, Potion, Armor, Inventory


@pytest.fixture
def inv():
    i = Inventory()
    i.add(Weapon("Dagger", 1, 5))
    i.add(Weapon("Sword", 3.5, 12))
    i.add(Potion("Elixir", 0.5, 30))
    i.add(Armor("Shield", 6, 8))
    return i


def test_total_weight(inv):
    assert inv.total_weight() == pytest.approx(11)


def test_total_weight_empty():
    assert Inventory().total_weight() == 0


def test_of_type_weapon(inv):
    assert [w.name for w in inv.of_type(Weapon)] == ["Dagger", "Sword"]


def test_of_type_item_returns_all(inv):
    assert len(inv.of_type(Item)) == 4


def test_of_type_no_matches():
    i = Inventory()
    i.add(Potion("P", 1, 1))
    assert i.of_type(Armor) == []


def test_strongest_weapon(inv):
    assert inv.strongest_weapon().name == "Sword"


def test_strongest_weapon_none_without_weapons():
    i = Inventory()
    i.add(Armor("A", 1, 1))
    assert i.strongest_weapon() is None
    assert Inventory().strongest_weapon() is None


@pytest.mark.parametrize("obj", [Weapon("W", 1, 1), Potion("P", 1, 1), Armor("A", 1, 1)])
def test_isinstance_item(obj):
    assert isinstance(obj, Item)


def test_weapon_is_not_potion():
    assert not isinstance(Weapon("W", 1, 1), Potion)


def test_subclass_attributes_set_via_super():
    w = Weapon("Axe", 4, 9)
    assert (w.name, w.weight, w.damage) == ("Axe", 4, 9)


def test_zero_weight_boundary():
    assert Item("Feather", 0).weight == 0


def test_add_rejects_non_item():
    with pytest.raises(TypeError):
        Inventory().add("sword")


def test_of_type_rejects_non_class(inv):
    with pytest.raises(TypeError):
        inv.of_type("Weapon")


@pytest.mark.parametrize("bad", [-1, "1", None])
def test_invalid_weight(bad):
    with pytest.raises(ValueError):
        Item("X", bad)


def test_invalid_stats():
    with pytest.raises(ValueError):
        Weapon("W", 1, -1)
    with pytest.raises(ValueError):
        Potion("P", 1, "a")
    with pytest.raises(ValueError):
        Armor("A", 1, None)
