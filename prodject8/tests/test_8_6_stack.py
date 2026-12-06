import pytest
from lab8.stack import Stack


def test_push_pop_lifo():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.pop() == 2 and s.pop() == 1


def test_peek_does_not_remove():
    s = Stack()
    s.push("a")
    assert s.peek() == "a" and s.size() == 1


def test_size():
    s = Stack()
    assert s.size() == 0
    for i in range(3):
        s.push(i)
    assert s.size() == 3


def test_pop_and_peek_on_empty():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


def test_does_not_inherit_from_list():
    assert not isinstance(Stack(), list) and list not in Stack.__mro__


@pytest.mark.parametrize("name", ["append", "insert", "sort", "extend", "remove", "reverse", "clear"])
def test_list_methods_are_not_available(name):
    assert not hasattr(Stack(), name)


def test_public_interface_is_exactly_the_stack_api():
    public = {n for n in dir(Stack()) if not n.startswith("_")}
    assert public == {"push", "pop", "peek", "size", "is_empty"}


def test_no_indexing_or_iteration():
    s = Stack()
    s.push(1)
    with pytest.raises(TypeError):
        s[0]
    with pytest.raises(TypeError):
        iter(s)


def test_is_empty():
    s = Stack()
    assert s.is_empty()
    s.push(1)
    assert not s.is_empty()


def test_stores_any_objects_including_none():
    s = Stack()
    s.push(None)
    assert s.size() == 1 and s.pop() is None


def test_stacks_are_independent():
    a, b = Stack(), Stack()
    a.push(1)
    assert b.size() == 0
