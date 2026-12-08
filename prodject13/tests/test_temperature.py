import pytest

from oop_tasks2 import Temperature


def test_from_fahrenheit():
    assert Temperature.from_fahrenheit(212).celsius == pytest.approx(100)
    assert Temperature.from_fahrenheit(32).celsius == pytest.approx(0)


def test_from_kelvin():
    assert Temperature.from_kelvin(273.15).celsius == pytest.approx(0)
    assert Temperature.from_kelvin(373.15).celsius == pytest.approx(100)


def test_to_fahrenheit_and_kelvin():
    t = Temperature(100)
    assert t.to_fahrenheit() == pytest.approx(212)
    assert t.to_kelvin() == pytest.approx(373.15)


def test_is_valid_boundary():
    assert Temperature.is_valid(-273.15)
    assert not Temperature.is_valid(-273.16)
    assert Temperature.is_valid(0)


@pytest.mark.parametrize("bad", ["10", None, True])
def test_is_valid_rejects_non_numbers(bad):
    assert not Temperature.is_valid(bad)


def test_below_absolute_zero_rejected():
    with pytest.raises(ValueError):
        Temperature(-300)
    with pytest.raises(ValueError):
        Temperature.from_kelvin(-1)


def test_invalid_type():
    with pytest.raises(TypeError):
        Temperature("10")
    with pytest.raises(TypeError):
        Temperature.from_fahrenheit("50")


def test_classmethod_returns_instance_of_cls():
    class Sub(Temperature):
        pass

    assert isinstance(Sub.from_kelvin(300), Sub)


def test_objects_are_independent():
    a, b = Temperature(10), Temperature(10)
    a.celsius = 50
    assert b.celsius == 10
