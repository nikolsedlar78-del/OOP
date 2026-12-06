import pytest
from lab8.computer import Computer, CPU, RAM, Disk

CPU_SPEC = {"name": "Ryzen 5", "value": 3.6, "price": 200}
RAM_SPEC = {"name": "Kingston", "value": 16, "price": 50}
DISK_SPEC = {"name": "Samsung SSD", "value": 512, "price": 70.5}


def make():
    return Computer(CPU_SPEC, RAM_SPEC, DISK_SPEC)


def test_total_price():
    assert make().total_price() == pytest.approx(320.5)


def test_spec_text():
    assert make().spec() == (
        "CPU: Ryzen 5 (3.6 GHz) - 200.00\n"
        "RAM: Kingston (16 GB) - 50.00\n"
        "Disk: Samsung SSD (512 GB) - 70.50\n"
        "Total: 320.50"
    )


def test_free_parts_boundary():
    c = Computer({**CPU_SPEC, "price": 0}, {**RAM_SPEC, "price": 0}, {**DISK_SPEC, "price": 0})
    assert c.total_price() == 0


def test_parts_are_not_exposed():
    c = make()
    public = [n for n in dir(c) if not n.startswith("_")]
    assert public == ["spec", "total_price"]


def test_changing_source_dicts_does_not_affect_computer():
    spec = dict(CPU_SPEC)
    c = Computer(spec, RAM_SPEC, DISK_SPEC)
    spec["price"] = 9999
    assert c.total_price() == pytest.approx(320.5)


def test_part_is_read_only():
    cpu = CPU("X", 3.0, 100)
    with pytest.raises(AttributeError):
        cpu.price = 1


@pytest.mark.parametrize("cls,unit", [(CPU, "GHz"), (RAM, "GB"), (Disk, "GB")])
def test_part_describe_units(cls, unit):
    assert cls("N", 2, 10).describe() == f"N (2 {unit})"


@pytest.mark.parametrize("bad", [None, [], ("a", 1, 2), "cpu"])
def test_specs_must_be_dicts(bad):
    with pytest.raises(TypeError):
        Computer(bad, RAM_SPEC, DISK_SPEC)


def test_missing_key_in_spec():
    with pytest.raises(TypeError):
        Computer({"name": "x", "value": 1}, RAM_SPEC, DISK_SPEC)


def test_invalid_part_data():
    with pytest.raises(ValueError):
        Computer({**CPU_SPEC, "price": -1}, RAM_SPEC, DISK_SPEC)
    with pytest.raises(ValueError):
        Computer(CPU_SPEC, {**RAM_SPEC, "value": 0}, DISK_SPEC)
    with pytest.raises(ValueError):
        Computer(CPU_SPEC, RAM_SPEC, {**DISK_SPEC, "name": ""})
