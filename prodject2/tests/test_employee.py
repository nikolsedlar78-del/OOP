import pytest

from oop_tasks import Employee


def test_default_salary():
    assert Employee("Іван").salary == 10000


def test_custom_salary():
    assert Employee("Олена", 25000).salary == 25000


def test_count_increments():
    Employee("A")
    Employee("B")
    assert Employee.count == 2


def test_count_is_shared_class_attribute():
    e = Employee("A")
    assert e.count == Employee.count == 1


def test_raise_salary():
    e = Employee("A", 10000)
    assert e.raise_salary(10) == 11000
    assert e.salary == 11000


def test_raise_zero_percent():
    e = Employee("A", 5000)
    assert e.raise_salary(0) == 5000


def test_zero_salary_allowed():
    assert Employee("A", 0).salary == 0


def test_negative_percent_rejected():
    with pytest.raises(ValueError):
        Employee("A").raise_salary(-5)


def test_invalid_name_and_salary():
    with pytest.raises(ValueError):
        Employee("  ")
    with pytest.raises(TypeError):
        Employee(123)
    with pytest.raises(ValueError):
        Employee("A", -1)
    with pytest.raises(TypeError):
        Employee("A", "100")


def test_failed_creation_does_not_change_count():
    with pytest.raises(ValueError):
        Employee("A", -1)
    assert Employee.count == 0
