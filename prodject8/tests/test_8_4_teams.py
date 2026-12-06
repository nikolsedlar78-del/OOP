import pytest
from lab8.teams import Employee, Team


def test_add_member_updates_both_sides():
    e, t = Employee("Ann", 1000), Team("Dev")
    t.add_member(e)
    assert t.members() == (e,) and e.teams() == (t,)


def test_employee_in_several_teams():
    e, t1, t2 = Employee("Ann", 1000), Team("Dev"), Team("QA")
    t1.add_member(e)
    t2.add_member(e)
    assert e.teams() == (t1, t2)


def test_remove_member_updates_both_sides():
    e, t1, t2 = Employee("Ann", 1000), Team("Dev"), Team("QA")
    t1.add_member(e)
    t2.add_member(e)
    t1.remove_member(e)
    assert t1.members() == () and e.teams() == (t2,)


def test_total_salary():
    t = Team("Dev")
    t.add_member(Employee("A", 1000))
    t.add_member(Employee("B", 1500.5))
    assert t.total_salary() == pytest.approx(2500.5)


def test_total_salary_empty_boundary():
    assert Team("Empty").total_salary() == 0


def test_salary_change_is_visible_in_every_team():
    e, t1, t2 = Employee("Ann", 1000), Team("A"), Team("B")
    t1.add_member(e)
    t2.add_member(e)
    e.salary = 2000
    assert t1.total_salary() == t2.total_salary() == 2000


def test_removed_member_no_longer_counts():
    a, b, t = Employee("A", 100), Employee("B", 200), Team("T")
    t.add_member(a)
    t.add_member(b)
    t.remove_member(a)
    assert t.total_salary() == 200 and len(t) == 1


def test_employee_survives_team_removal():
    e, t = Employee("Ann", 1000), Team("Dev")
    t.add_member(e)
    t.remove_member(e)
    assert e.salary == 1000 and e.teams() == ()


def test_duplicate_member_rejected():
    e, t = Employee("Ann", 1000), Team("Dev")
    t.add_member(e)
    with pytest.raises(ValueError):
        t.add_member(e)
    assert e.teams() == (t,)


def test_remove_non_member_rejected():
    with pytest.raises(ValueError):
        Team("Dev").remove_member(Employee("Ann", 1000))


def test_add_non_employee_rejected():
    with pytest.raises(TypeError):
        Team("Dev").add_member("Ann")


def test_returned_collections_are_tuples_and_copies():
    e, t = Employee("Ann", 1000), Team("Dev")
    t.add_member(e)
    members, teams = t.members(), e.teams()
    assert isinstance(members, tuple) and isinstance(teams, tuple)
    t.remove_member(e)
    assert members == (e,)   # знімок не змінився


def test_same_name_different_objects_are_distinct():
    a1, a2, t = Employee("Ann", 1), Employee("Ann", 2), Team("T")
    t.add_member(a1)
    t.add_member(a2)
    assert len(t) == 2


@pytest.mark.parametrize("bad", [-1, "100", None, True])
def test_invalid_salary(bad):
    with pytest.raises(ValueError):
        Employee("Ann", bad)
    e = Employee("Ann", 100)
    with pytest.raises(ValueError):
        e.salary = bad
