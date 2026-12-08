import pytest

from task_10_7 import BST


def test_insert_contains_len():
    t = BST([5, 3, 8, 1, 4])
    assert len(t) == 5
    assert 4 in t and 7 not in t
    assert t.insert(3) is False and len(t) == 5


def test_inorder_sorted():
    t = BST([5, 3, 8, 1, 4, 9, 7])
    assert list(t) == [1, 3, 4, 5, 7, 8, 9]


def test_height():
    assert BST().height() == 0
    assert BST([1]).height() == 1
    assert BST([2, 1, 3]).height() == 2
    assert BST([1, 2, 3, 4]).height() == 4


def test_min_max():
    t = BST([5, 3, 8, 1])
    assert t.min() == 1 and t.max() == 8
    assert BST([7]).min() == BST([7]).max() == 7


def test_empty_tree():
    t = BST()
    assert len(t) == 0 and list(t) == [] and 1 not in t
    with pytest.raises(ValueError):
        t.min()
    with pytest.raises(ValueError):
        t.max()
