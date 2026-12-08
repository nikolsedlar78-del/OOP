import pytest

from oop_tasks2 import Money


def test_from_float():
    assert Money.from_float(12.5).kopecks == 1250
    assert Money.from_float(0).kopecks == 0


def test_from_float_binary_error_is_avoided():
    assert Money.from_float(0.29).kopecks == 29
    assert Money.from_float(1.1).kopecks == 110
    assert Money.from_float(2.675).kopecks == 268


@pytest.mark.parametrize(
    "text, kopecks",
    [("12.50", 1250), ("12.5", 1250), ("12,50", 1250), ("7", 700), ("0.05", 5), (" 3.00 ", 300)],
)
def test_from_string(text, kopecks):
    assert Money.from_string(text).kopecks == kopecks


def test_str_format():
    assert str(Money(1250)) == "12.50 грн"
    assert str(Money(5)) == "0.05 грн"
    assert str(Money(0)) == "0.00 грн"
    assert str(Money(100)) == "1.00 грн"


def test_to_float():
    assert Money(1250).to_float() == 12.5


@pytest.mark.parametrize("bad", ["12.505", "abc", "", "-5", "1.2.3", "12 грн"])
def test_from_string_invalid(bad):
    with pytest.raises(ValueError):
        Money.from_string(bad)


def test_negative_and_non_finite():
    with pytest.raises(ValueError):
        Money(-1)
    with pytest.raises(ValueError):
        Money.from_float(-0.01)
    with pytest.raises(ValueError):
        Money.from_float(float("nan"))
    with pytest.raises(ValueError):
        Money.from_float(float("inf"))


def test_invalid_types():
    with pytest.raises(TypeError):
        Money(12.5)
    with pytest.raises(TypeError):
        Money.from_float("12.5")
    with pytest.raises(TypeError):
        Money.from_string(12.5)


def test_equality():
    assert Money.from_string("1.00") == Money(100)
    assert Money(100) != Money(101)
