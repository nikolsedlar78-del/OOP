import pytest

from oop_tasks2 import Registry


@pytest.fixture(autouse=True)
def clean_registry():
    Registry.clear()
    yield
    Registry.clear()


def test_all_lists_created_instances():
    a, b = Registry("a"), Registry("b")
    assert Registry.all() == [a, b]


def test_find_by_name():
    Registry("a")
    b = Registry("b")
    assert Registry.find("b") is b


def test_find_unknown_returns_none():
    assert Registry.find("нема") is None


def test_clear_empties_registry():
    Registry("a")
    Registry.clear()
    assert Registry.all() == []
    assert Registry.find("a") is None


def test_empty_registry():
    assert Registry.all() == []


def test_all_returns_copy():
    Registry("a")
    Registry.all().clear()
    assert len(Registry.all()) == 1


def test_duplicate_names_find_first():
    first = Registry("x")
    Registry("x")
    assert Registry.find("x") is first
    assert len(Registry.all()) == 2


def test_invalid_name():
    with pytest.raises(ValueError):
        Registry("")
    with pytest.raises(ValueError):
        Registry(None)
    assert Registry.all() == []  # невдалі об'єкти не потрапили до реєстру
