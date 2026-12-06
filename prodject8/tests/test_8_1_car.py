import pytest
from lab8.car import Car, Engine


def test_engine_state():
    e = Engine(100)
    assert not e.running
    e.start()
    assert e.running
    e.stop()
    assert not e.running


def test_car_start_stop_delegate_to_engine():
    c = Car("Audi", 150)
    c.start()
    assert c.engine_running
    c.stop()
    assert not c.engine_running


def test_drive_increases_mileage():
    c = Car("Audi", 150)
    c.start()
    assert c.drive(10) == 10
    c.drive(5.5)
    assert c.mileage == 15.5


def test_drive_without_running_engine_fails():
    c = Car("Audi", 150)
    with pytest.raises(RuntimeError):
        c.drive(10)
    assert c.mileage == 0


def test_drive_after_stop_fails():
    c = Car("Audi", 150)
    c.start()
    c.stop()
    with pytest.raises(RuntimeError):
        c.drive(1)


def test_drive_zero_km_boundary():
    c = Car("Audi", 150)
    c.start()
    assert c.drive(0) == 0


@pytest.mark.parametrize("bad", [-1, "10", None, float("nan")])
def test_drive_invalid_distance(bad):
    c = Car("Audi", 150)
    c.start()
    with pytest.raises(ValueError):
        c.drive(bad)


def test_engine_is_not_exposed():
    c = Car("Audi", 150)
    assert not hasattr(c, "engine")
    assert not any(isinstance(v, Engine) for n, v in vars(c).items() if not n.startswith("_"))


def test_mileage_is_read_only():
    c = Car("Audi", 150)
    with pytest.raises(AttributeError):
        c.mileage = 999


def test_each_car_owns_its_own_engine():
    a, b = Car("A", 100), Car("B", 100)
    a.start()
    assert a.engine_running and not b.engine_running


def test_engine_power():
    assert Car("A", 120).engine_power == 120


@pytest.mark.parametrize("model,power", [("", 100), (None, 100), ("A", 0), ("A", -5), ("A", "x")])
def test_invalid_car_data(model, power):
    with pytest.raises(ValueError):
        Car(model, power)
