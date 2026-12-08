import pytest
from task_9_7 import ContractError, Stack, ensures, isqrt, requires


@pytest.mark.parametrize("n,r", [(0, 0), (1, 1), (15, 3), (16, 4), (10**12, 10**6)])
def test_isqrt_values(n, r):
    assert isqrt(n) == r


def test_isqrt_negative_violates_precondition():
    with pytest.raises(ContractError) as info:
        isqrt(-1)
    assert info.value.kind == "precondition"
    assert info.value.func_name == "isqrt"


def test_postcondition_violation_detected():
    @ensures(lambda r, n: r * r <= n < (r + 1) ** 2, "r*r <= n < (r+1)^2")
    def bad_isqrt(n):
        return n  # хибна реалізація

    assert bad_isqrt(1) == 1
    with pytest.raises(ContractError) as info:
        bad_isqrt(10)
    assert info.value.kind == "postcondition"


def test_stack_pop_ok():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.pop() == 2
    assert s.pop() == 1


def test_stack_pop_empty_raises():
    with pytest.raises(ContractError) as info:
        Stack().pop()
    assert info.value.kind == "precondition"


def test_requires_with_kwargs_and_wraps():
    @requires(lambda x, y=0: x > y, "x > y")
    def f(x, y=0):
        """doc"""
        return x - y

    assert f(3, y=1) == 2
    assert f.__name__ == "f" and f.__doc__ == "doc"
    with pytest.raises(ContractError):
        f(1, y=5)
