import pytest

from oop_tasks import Stack


def test_push_pop_lifo_order():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1


def test_pop_empty_returns_none():
    assert Stack().pop() is None


def test_peek_does_not_remove():
    s = Stack()
    s.push(10)
    assert s.peek() == 10
    assert s.size() == 1


def test_peek_empty_returns_none():
    assert Stack().peek() is None


def test_size_and_is_empty():
    s = Stack()
    assert s.is_empty()
    assert s.size() == 0
    s.push(5)
    assert not s.is_empty()
    assert s.size() == 1
    s.pop()
    assert s.is_empty()


@pytest.mark.parametrize("bad", ["1", 1.5, None, True])
def test_push_non_integer(bad):
    with pytest.raises(TypeError):
        Stack().push(bad)


def test_negative_and_zero_values_allowed():
    s = Stack()
    s.push(0)
    s.push(-7)
    assert s.pop() == -7
    assert s.pop() == 0


def test_objects_are_independent():
    a, b = Stack(), Stack()
    a.push(1)
    assert b.is_empty()
