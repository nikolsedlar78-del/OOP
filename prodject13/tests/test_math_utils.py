import pytest

from oop_tasks2 import MathUtils


@pytest.mark.parametrize(
    "a, b, expected", [(12, 18, 6), (0, 5, 5), (7, 0, 7), (0, 0, 0), (-12, 18, 6), (17, 13, 1)]
)
def test_gcd(a, b, expected):
    assert MathUtils.gcd(a, b) == expected


@pytest.mark.parametrize("n", [2, 3, 17, 97])
def test_is_prime_true(n):
    assert MathUtils.is_prime(n)


@pytest.mark.parametrize("n", [-5, 0, 1, 4, 9, 100])
def test_is_prime_false(n):
    assert not MathUtils.is_prime(n)


@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
def test_factorial(n, expected):
    assert MathUtils.factorial(n) == expected


@pytest.mark.parametrize("n, expected", [(0, 0), (1, 1), (2, 1), (10, 55), (50, 12586269025)])
def test_fibonacci(n, expected):
    assert MathUtils.fibonacci(n) == expected


def test_negative_arguments():
    with pytest.raises(ValueError):
        MathUtils.factorial(-1)
    with pytest.raises(ValueError):
        MathUtils.fibonacci(-1)


@pytest.mark.parametrize("bad", [2.5, "7", None, True])
def test_non_integer_arguments(bad):
    for func in (MathUtils.is_prime, MathUtils.factorial, MathUtils.fibonacci):
        with pytest.raises(TypeError):
            func(bad)
    with pytest.raises(TypeError):
        MathUtils.gcd(bad, 2)


def test_works_without_instance():
    assert MathUtils.gcd(4, 6) == 2
