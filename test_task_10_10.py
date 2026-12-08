import pytest

from task_10_10 import Inventory


def test_validation():
    inv = Inventory()
    inv["a"] = 0
    with pytest.raises(ValueError):
        inv["a"] = -1
    with pytest.raises(TypeError):
        inv["a"] = 1.5
    with pytest.raises(TypeError):
        inv["a"] = True
    assert inv["a"] == 0


def test_free_methods():
    inv = Inventory({"a": 1}, b=2)
    assert inv.get("a") == 1 and inv.get("zzz", 7) == 7
    inv.update({"c": 3, "a": 10})
    assert dict(inv.items()) == {"a": 10, "b": 2, "c": 3}
    assert inv.pop("b") == 2 and "b" not in inv
    assert inv.pop("nope", None) is None
    assert inv.setdefault("d", 4) == 4


def test_update_validates_and_eq():
    inv = Inventory(a=1)
    with pytest.raises(ValueError):
        inv.update({"x": -5})
    assert inv == {"a": 1} and inv == Inventory(a=1) and inv != Inventory(a=2)


def test_total_and_len():
    inv = Inventory()
    assert inv.total() == 0 and len(inv) == 0
    inv["a"], inv["b"] = 3, 4
    assert inv.total() == 7 and len(inv) == 2


def test_missing_key_and_delete():
    inv = Inventory(a=1)
    with pytest.raises(KeyError):
        inv["zzz"]
    del inv["a"]
    with pytest.raises(KeyError):
        del inv["a"]
