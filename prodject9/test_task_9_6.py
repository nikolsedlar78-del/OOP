import pytest
from task_9_6 import Resource, opened


def test_class_nested_order():
    log = []
    with Resource("a", log), Resource("b", log):
        log.append("work")
    assert log == ["open a", "open b", "work", "close b", "close a"]


def test_function_nested_order():
    log = []
    with opened("a", log):
        with opened("b", log):
            pass
    assert log == ["open a", "open b", "close b", "close a"]


def test_class_closes_on_error():
    log = []
    with pytest.raises(ValueError):
        with Resource("a", log):
            raise ValueError
    assert log == ["open a", "close a"]


def test_function_closes_on_error_in_inner():
    log = []
    with pytest.raises(RuntimeError):
        with opened("a", log):
            with opened("b", log):
                raise RuntimeError
    assert log == ["open a", "open b", "close b", "close a"]


def test_as_value():
    log = []
    with Resource("r", log) as r, opened("x", log) as x:
        assert r.name == "r" and x == "x"
