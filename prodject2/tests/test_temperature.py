import pytest

from oop_tasks import Temperature


def test_basic_creation():
    assert Temperature(25).celsius == 25


def test_from_fahrenheit():
    assert Temperature.from_fahrenheit(212).celsius == pytest.approx(100)
    assert Temperature.from_fahrenheit(32).celsius == pytest.approx(0)


def test_from_kelvin():
    assert Temperature.from_kelvin(300).celsius == pytest.approx(26.85)


def test_to_fahrenheit():
    assert Temperature(100).to_fahrenheit() == pytest.approx(212)
    assert Temperature(-40).to_fahrenheit() == pytest.approx(-40)


def test_to_kelvin():
    assert Temperature(0).to_kelvin() == pytest.approx(273.15)


def test_is_valid_static():
    assert Temperature.is_valid(0) is True
    assert Temperature.is_valid(-300) is False
    assert Temperature.is_valid("abc") is False


def test_absolute_zero_boundary():
    assert Temperature.is_valid(-273.15) is True
    assert Temperature.from_kelvin(0).celsius == pytest.approx(-273.15)
    assert Temperature.from_fahrenheit(-459.67).celsius == pytest.approx(-273.15)


def test_below_absolute_zero_rejected():
    with pytest.raises(ValueError):
        Temperature(-273.16)
    with pytest.raises(ValueError):
        Temperature.from_kelvin(-1)


def test_wrong_type_rejected():
    with pytest.raises(TypeError):
        Temperature("hot")
