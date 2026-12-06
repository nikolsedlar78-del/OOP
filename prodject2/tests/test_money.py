import pytest

from oop_tasks import Money


def test_creation_and_to_float():
    assert Money(1250).to_float() == 12.5


def test_from_float():
    assert Money.from_float(12.5).kopecks == 1250
    assert Money.from_float(0.1).kopecks == 10
    assert Money.from_float(19.99).kopecks == 1999


def test_from_float_rounding():
    assert Money.from_float(1.005).kopecks == 101
    assert Money.from_float(2).kopecks == 200


def test_from_string():
    assert Money.from_string("12.50").kopecks == 1250
    assert Money.from_string("12").kopecks == 1200
    assert Money.from_string("0.5").kopecks == 50
    assert Money.from_string("7,25").kopecks == 725


def test_str_format():
    assert str(Money(1250)) == "12.50 грн"
    assert str(Money(5)) == "0.05 грн"
    assert str(Money(100)) == "1.00 грн"


def test_zero():
    assert Money(0).kopecks == 0
    assert str(Money(0)) == "0.00 грн"


def test_equality():
    assert Money(100) == Money.from_string("1.00")
    assert Money(100) != Money(101)


def test_negative_rejected():
    with pytest.raises(ValueError):
        Money(-1)
    with pytest.raises(ValueError):
        Money.from_float(-1.5)


def test_bad_input_rejected():
    with pytest.raises(TypeError):
        Money(1.5)
    with pytest.raises(TypeError):
        Money.from_float("1")
    with pytest.raises(ValueError):
        Money.from_float(float("nan"))
    for bad in ("abc", "1.234", "-5", "", "1.2.3"):
        with pytest.raises(ValueError):
            Money.from_string(bad)
