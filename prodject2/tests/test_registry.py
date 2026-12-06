import pytest

from oop_tasks import Registry


def test_empty_at_start():
    assert Registry.all() == []


def test_all_returns_created_instances_in_order():
    a, b = Registry("a"), Registry("b")
    assert Registry.all() == [a, b]


def test_find_existing():
    Registry("a")
    b = Registry("b")
    assert Registry.find("b") is b


def test_find_missing_returns_none():
    Registry("a")
    assert Registry.find("zzz") is None


def test_find_returns_first_of_duplicates():
    first = Registry("x")
    Registry("x")
    assert Registry.find("x") is first


def test_clear():
    Registry("a")
    Registry.clear()
    assert Registry.all() == []
    assert Registry.find("a") is None


def test_all_returns_copy():
    Registry("a")
    items = Registry.all()
    items.clear()
    assert len(Registry.all()) == 1


def test_registry_is_class_level():
    a = Registry("a")
    assert a._instances is Registry._instances


def test_invalid_name():
    with pytest.raises(ValueError):
        Registry("")
    with pytest.raises(TypeError):
        Registry(None)
    assert Registry.all() == []
