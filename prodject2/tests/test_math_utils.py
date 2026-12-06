import pytest

from oop_tasks import MathUtils


def test_gcd_basic():
    assert MathUtils.gcd(12, 18) == 6
    assert MathUtils.gcd(17, 5) == 1


def test_gcd_zero_and_negative():
    assert MathUtils.gcd(0, 5) == 5
    assert MathUtils.gcd(0, 0) == 0
    assert MathUtils.gcd(-12, 18) == 6


def test_is_prime():
    assert [n for n in range(15) if MathUtils.is_prime(n)] == [2, 3, 5, 7, 11, 13]
    assert MathUtils.is_prime(97) is True
    assert MathUtils.is_prime(100) is False


def test_is_prime_boundary():
    assert MathUtils.is_prime(0) is False
    assert MathUtils.is_prime(1) is False
    assert MathUtils.is_prime(-7) is False
    assert MathUtils.is_prime(2) is True


def test_factorial():
    assert MathUtils.factorial(5) == 120
    assert MathUtils.factorial(10) == 3628800


def test_factorial_zero_and_one():
    assert MathUtils.factorial(0) == 1
    assert MathUtils.factorial(1) == 1


def test_fibonacci():
    assert [MathUtils.fibonacci(n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert MathUtils.fibonacci(50) == 12586269025


def test_negative_arguments_rejected():
    with pytest.raises(ValueError):
        MathUtils.factorial(-1)
    with pytest.raises(ValueError):
        MathUtils.fibonacci(-1)


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        MathUtils.gcd(1.5, 2)
    with pytest.raises(TypeError):
        MathUtils.is_prime("7")
    with pytest.raises(TypeError):
        MathUtils.factorial(True)
