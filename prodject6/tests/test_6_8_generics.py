import pytest
from lab6.generics import largest, Score, TypedList


def test_largest_numbers():
    assert largest([3, 9, 2]) == 9
    assert largest([-5, -2, -9]) == -2


def test_largest_strings():
    assert largest(["pear", "apple", "zebra"]) == "zebra"


def test_largest_with_key_first_on_tie():
    assert largest(["aa", "bbb", "cc", "ddd"], key=len) == "bbb"


def test_largest_custom_class_with_only_lt():
    a, b, c = Score(5), Score(20), Score(7)
    assert largest([a, b, c]) is b


def test_largest_key_on_tuples():
    assert largest([(1, "x"), (3, "y"), (2, "z")], key=lambda t: t[0]) == (3, "y")


def test_largest_single_and_generator():
    assert largest([42]) == 42
    assert largest(x * x for x in range(4)) == 9


def test_largest_empty():
    with pytest.raises(ValueError):
        largest([])


def test_largest_incomparable():
    with pytest.raises(TypeError):
        largest([1, "a"])


def test_typed_list_accepts_matching_type():
    t = TypedList(int)
    t.append(1)
    t.extend([2, 3])
    t.insert(0, 0)
    assert list(t) == [0, 1, 2, 3] and len(t) == 4


def test_typed_list_rejects_wrong_type():
    t = TypedList(int)
    with pytest.raises(TypeError):
        t.append("a")
    with pytest.raises(TypeError):
        t.insert(0, 1.5)
    assert len(t) == 0


def test_typed_list_initial_iterable():
    assert list(TypedList(str, ["a", "b"])) == ["a", "b"]
    with pytest.raises(TypeError):
        TypedList(str, ["a", 1])


def test_typed_list_setitem_checked():
    t = TypedList(int, [1, 2, 3])
    t[0] = 10
    assert t[0] == 10
    with pytest.raises(TypeError):
        t[1] = "x"
    t[0:2] = [7, 8]
    assert list(t) == [7, 8, 3]
    with pytest.raises(TypeError):
        t[0:1] = ["bad"]


def test_typed_list_indexing_and_delete():
    t = TypedList(int, [1, 2, 3])
    assert t[-1] == 3 and t[0:2] == [1, 2]
    del t[0]
    assert list(t) == [2, 3]
    assert t.pop() == 3


def test_typed_list_empty_boundary():
    t = TypedList(int)
    assert len(t) == 0 and list(t) == []
    with pytest.raises(IndexError):
        t[0]


def test_typed_list_accepts_subclasses_and_custom_types():
    class Special(Score):
        pass
    t = TypedList(Score, [Score(1), Special(2)])
    assert len(t) == 2


def test_typed_list_is_strict_for_float():
    with pytest.raises(TypeError):
        TypedList(float, [1])


def test_typed_list_invalid_item_type():
    with pytest.raises(TypeError):
        TypedList("int")


def test_typed_list_repr_and_largest_together():
    t = TypedList(int, [4, 8, 1])
    assert repr(t) == "TypedList(int, [4, 8, 1])"
    assert largest(t) == 8
