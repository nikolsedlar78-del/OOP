import pytest

from task_10_4 import Countdown, Fibonacci


def test_fibonacci_values():
    assert list(Fibonacci(8)) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert list(Fibonacci(0)) == []
    assert list(Fibonacci(1)) == [0]


def test_fibonacci_exhausted_after_first_pass():
    f = Fibonacci(5)
    assert list(f) == [0, 1, 1, 2, 3]
    assert list(f) == []
    with pytest.raises(StopIteration):
        next(f)


def test_countdown_reusable():
    c = Countdown(3)
    assert list(c) == [3, 2, 1]
    assert list(c) == [3, 2, 1]


def test_countdown_independent_iterations():
    c = Countdown(3)
    a, b = iter(c), iter(c)
    assert next(a) == 3 and next(a) == 2 and next(b) == 3


def test_countdown_zero_and_invalid():
    assert list(Countdown(0)) == []
    with pytest.raises(ValueError):
        Countdown(-1)
    with pytest.raises(ValueError):
        Fibonacci(-1)
