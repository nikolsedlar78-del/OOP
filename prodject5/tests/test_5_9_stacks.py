import pytest
from lab5.stacks import Stack, LimitedStack, CountingStack, StackFullError


def test_stack_push_pop_lifo():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.pop() == 2 and s.pop() == 1


def test_stack_pop_empty():
    with pytest.raises(IndexError):
        Stack().pop()


def test_stack_peek_and_len():
    s = Stack()
    s.push("a")
    assert s.peek() == "a" and len(s) == 1


def test_limited_stack_allows_up_to_max():
    s = LimitedStack(2)
    s.push(1)
    s.push(2)
    assert len(s) == 2


def test_limited_stack_overflow():
    s = LimitedStack(1)
    s.push(1)
    with pytest.raises(StackFullError):
        s.push(2)
    assert len(s) == 1


def test_limited_stack_pop_frees_space():
    s = LimitedStack(1)
    s.push(1)
    s.pop()
    s.push(2)
    assert s.peek() == 2


def test_limited_stack_inherits_pop_empty_error():
    with pytest.raises(IndexError):
        LimitedStack(3).pop()


@pytest.mark.parametrize("bad", [0, -1, 1.5, "3", None])
def test_limited_stack_invalid_max(bad):
    with pytest.raises(ValueError):
        LimitedStack(bad)


def test_counting_stack_counts_pushes():
    s = CountingStack()
    for i in range(5):
        s.push(i)
    assert s.push_count == 5


def test_counting_stack_pop_does_not_count():
    s = CountingStack()
    s.push(1)
    s.pop()
    assert s.push_count == 1 and s.is_empty()


def test_counting_stack_initial_zero():
    assert CountingStack().push_count == 0


@pytest.mark.parametrize("obj", [LimitedStack(1), CountingStack()])
def test_isinstance_stack(obj):
    assert isinstance(obj, Stack)


def test_counting_is_not_limited():
    assert not isinstance(CountingStack(), LimitedStack)
