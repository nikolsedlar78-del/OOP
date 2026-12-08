import pytest

from oop_tasks import Car


def test_refuel_and_range():
    car = Car("Toyota", tank_capacity=50, consumption=10)
    assert car.refuel(20) == 20
    assert car.range_left() == pytest.approx(200)


def test_refuel_not_above_capacity():
    car = Car("Toyota", 50, 10, fuel=45)
    assert car.refuel(20) == 5
    assert car.fuel == 50


def test_drive_regular():
    car = Car("Toyota", 50, 10, fuel=30)
    assert car.drive(100) == 100
    assert car.fuel == pytest.approx(20)


def test_drive_limited_by_fuel():
    car = Car("Toyota", 50, 10, fuel=5)  # вистачить на 50 км
    assert car.drive(120) == pytest.approx(50)
    assert car.fuel == pytest.approx(0)
    assert car.range_left() == pytest.approx(0)


def test_drive_with_empty_tank():
    assert Car("Toyota", 50, 10).drive(10) == 0


def test_zero_values_are_ok():
    car = Car("Toyota", 50, 10, fuel=10)
    assert car.drive(0) == 0
    assert car.refuel(0) == 0


def test_negative_arguments():
    car = Car("Toyota", 50, 10, fuel=10)
    with pytest.raises(ValueError):
        car.drive(-5)
    with pytest.raises(ValueError):
        car.refuel(-1)


@pytest.mark.parametrize(
    "capacity, consumption, fuel",
    [(0, 10, 0), (-50, 10, 0), (50, 0, 0), (50, -1, 0), (50, 10, 60), (50, 10, -1)],
)
def test_invalid_constructor_values(capacity, consumption, fuel):
    with pytest.raises(ValueError):
        Car("Toyota", capacity, consumption, fuel)


def test_invalid_types():
    with pytest.raises(TypeError):
        Car("Toyota", "50", 10)
    with pytest.raises(TypeError):
        Car("Toyota", 50, 10).drive("100")


def test_objects_are_independent():
    a = Car("A", 50, 10, fuel=30)
    b = Car("B", 50, 10, fuel=30)
    a.drive(100)
    assert b.fuel == 30
