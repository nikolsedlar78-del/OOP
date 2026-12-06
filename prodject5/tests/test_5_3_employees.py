import pytest
from lab5.employees import Employee, Manager, Developer, total_payroll


def test_employee_pay():
    assert Employee("Ann", 1000).pay() == 1000


def test_manager_pay_adds_bonus():
    assert Manager("Bob", 1000, 300).pay() == 1300


def test_developer_pay_adds_level_allowance():
    assert Developer("Eve", 1000, 3).pay() == 1000 + 3 * Developer.LEVEL_STEP


def test_total_payroll_mixed():
    staff = [Employee("A", 100), Manager("B", 100, 50), Developer("C", 100, 1)]
    assert total_payroll(staff) == 100 + 150 + 300


def test_total_payroll_empty():
    assert total_payroll([]) == 0


@pytest.mark.parametrize("obj", [Manager("B", 1, 1), Developer("C", 1, 1)])
def test_isinstance_employee(obj):
    assert isinstance(obj, Employee)


def test_manager_is_not_developer():
    assert not isinstance(Manager("B", 1, 1), Developer)


def test_total_payroll_rejects_non_employee():
    with pytest.raises(TypeError):
        total_payroll([Employee("A", 1), "not an employee"])


def test_zero_rate_and_zero_bonus_boundary():
    assert Manager("B", 0, 0).pay() == 0


def test_negative_rate():
    with pytest.raises(ValueError):
        Employee("A", -1)


def test_negative_bonus():
    with pytest.raises(ValueError):
        Manager("B", 100, -5)


@pytest.mark.parametrize("level", [0, 6, 2.5, "3", True])
def test_invalid_level(level):
    with pytest.raises(ValueError):
        Developer("C", 100, level)
