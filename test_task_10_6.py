import pytest

from task_10_6 import SortedList


def test_always_sorted():
    s = SortedList([5, 1, 3])
    for x in (4, 0, 9, 3):
        s.add(x)
    assert list(s) == [0, 1, 3, 3, 4, 5, 9]
    assert len(s) == 7


def test_contains_and_getitem():
    s = SortedList([10, 20, 30])
    assert 20 in s and 25 not in s and 5 not in s and 99 not in s
    assert s[0] == 10 and s[-1] == 30
    assert isinstance(s[1:], SortedList) and list(s[1:]) == [20, 30]


def test_remove_ok_and_error():
    s = SortedList([1, 2, 3])
    s.remove(2)
    assert list(s) == [1, 3]
    with pytest.raises(ValueError):
        s.remove(2)
    with pytest.raises(ValueError):
        SortedList().remove(1)


def test_empty_and_repr():
    s = SortedList()
    assert len(s) == 0 and 1 not in s and list(s) == []
    assert repr(SortedList([2, 1])) == "SortedList([1, 2])"
    with pytest.raises(IndexError):
        s[0]


def test_remove_duplicate_removes_one():
    s = SortedList([1, 1, 2])
    s.remove(1)
    assert list(s) == [1, 2]
