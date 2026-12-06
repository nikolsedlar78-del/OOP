import pytest
from lab6.dispatch import describe, Calculator


def test_describe_int():
    assert describe(5) == "integer 5 (odd)"
    assert describe(4) == "integer 4 (even)"
    assert describe(0) == "integer 0 (even)"


def test_describe_float():
    assert describe(3.14159) == "float 3.14"


def test_describe_str():
    assert describe("hi") == "string of length 2: 'hi'"
    assert describe("") == "string of length 0: ''"


def test_describe_list_and_dict():
    assert describe([1, 2, 3]) == "list of 3 items"
    assert describe([]) == "list of 0 items"
    assert describe({"a": 1}) == "dict with 1 keys"


def test_describe_default():
    assert describe(None) == "object of type NoneType"
    assert describe((1, 2)) == "object of type tuple"


def test_describe_bool_is_not_treated_as_int():
    assert describe(True) == "boolean True"


def test_describe_is_singledispatch():
    assert hasattr(describe, "register") and hasattr(describe, "dispatch")


def test_add_numbers():
    assert Calculator().add(1, 2, 3) == 6
    assert Calculator().add(1.5, 2) == 3.5


def test_add_strings():
    assert Calculator().add("a", "b", "c") == "abc"


def test_add_empty_and_single():
    assert Calculator().add() == 0
    assert Calculator().add(5) == 5
    assert Calculator().add("x") == "x"


@pytest.mark.parametrize("args", [(1, "a"), ("a", 1), (None,), ([1], [2]), (True, 1), (1, True)])
def test_add_invalid_types(args):
    with pytest.raises(TypeError):
        Calculator().add(*args)
