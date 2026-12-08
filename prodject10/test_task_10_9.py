import pytest

from task_10_9 import Employee, dept_totals, group_by, sort_employees, top_n

E = [Employee("a", "IT", 100), Employee("b", "HR", 50),
     Employee("c", "IT", 300), Employee("d", "HR", 70)]


def test_sort():
    assert [e.name for e in sort_employees(E)] == ["d", "b", "c", "a"]
    assert sort_employees([]) == []


def test_group_by():
    g = group_by(E, key=lambda e: e.dept)
    assert set(g) == {"IT", "HR"}
    assert [e.name for e in g["IT"]] == ["a", "c"]
    assert group_by([], key=len) == {}


def test_top_n():
    assert [e.name for e in top_n(E, 2)] == ["c", "a"]
    assert top_n(E, 0) == []
    assert len(top_n(E, 10)) == 4
    with pytest.raises(ValueError):
        top_n(E, -1)


def test_dept_totals():
    assert dept_totals(E) == {"IT": 400, "HR": 120}
    assert dept_totals([]) == {}


def test_employee_is_immutable():
    with pytest.raises(Exception):
        E[0].salary = 1
