import pytest
from lab5.vehicles import Vehicle, Car, Bike, Truck


def test_wheels():
    assert Car("Audi", 200).wheels() == 4
    assert Bike("BMX", 30).wheels() == 2
    assert Truck("MAN", 90, 20).wheels() == 6


def test_describe_car():
    assert Car("Audi", 200).describe() == "Car: Audi, 200 km/h, 4 wheels"


def test_describe_bike():
    assert Bike("BMX", 30).describe() == "Bike: BMX, 30 km/h, 2 wheels"


def test_describe_truck_extends_with_capacity():
    d = Truck("MAN", 90, 20).describe()
    assert d.startswith("Truck: MAN, 90 km/h, 6 wheels")
    assert d.endswith("capacity 20 t")


@pytest.mark.parametrize("obj", [Car("A", 1), Bike("B", 1), Truck("C", 1, 1)])
def test_isinstance_vehicle(obj):
    assert isinstance(obj, Vehicle)


def test_truck_is_not_car():
    assert not isinstance(Truck("C", 1, 1), Car)


def test_base_wheels_not_implemented():
    with pytest.raises(NotImplementedError):
        Vehicle("X", 10).wheels()


def test_zero_speed_boundary():
    assert Car("Audi", 0).speed == 0


def test_negative_speed():
    with pytest.raises(ValueError):
        Car("Audi", -5)


@pytest.mark.parametrize("bad", ["", None, 7])
def test_invalid_brand(bad):
    with pytest.raises(ValueError):
        Bike(bad, 10)


@pytest.mark.parametrize("bad", [0, -3, "x", None])
def test_invalid_capacity(bad):
    with pytest.raises(ValueError):
        Truck("MAN", 90, bad)
