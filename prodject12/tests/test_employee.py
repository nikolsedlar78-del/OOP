import pytest

from oop_tasks2 import Employee


def test_default_salary():
    assert Employee("Іван").salary == 10000


def test_count_grows_with_each_object():
    before = Employee.count
    Employee("А")
    Employee("Б", 20000)
    assert Employee.count == before + 2


def test_count_is_class_attribute_not_instance():
    e = Employee("А")
    assert "count" not in vars(e)


def test_raise_salary():
    e = Employee("А", 10000)
    assert e.raise_salary(10) == 11000.0
    assert e.salary == 11000.0


def test_raise_salary_zero_percent():
    e = Employee("А", 500)
    e.raise_salary(0)
    assert e.salary == 500


@pytest.mark.parametrize("bad", [-1, -0.1])
def test_negative_percent(bad):
    with pytest.raises(ValueError):
        Employee("А").raise_salary(bad)


def test_invalid_arguments():
    with pytest.raises(ValueError):
        Employee("")
    with pytest.raises(ValueError):
        Employee("А", -5)
    with pytest.raises(TypeError):
        Employee("А", "10000")
    with pytest.raises(TypeError):
        Employee("А").raise_salary("10")


def test_objects_are_independent():
    a, b = Employee("А"), Employee("Б")
    a.raise_salary(50)
    assert b.salary == 10000
