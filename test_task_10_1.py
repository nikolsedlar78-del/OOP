from dataclasses import asdict, replace

from task_10_1 import Point, Student


def test_eq_and_repr():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(2, 1)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    assert "КН-21" in repr(Student("Ola"))


def test_point_sorting_and_comparison():
    pts = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sorted(pts) == [Point(1, 2), Point(1, 5), Point(2, 1)]
    assert Point(0, 9) < Point(1, 0)
    assert sorted([]) == []


def test_asdict_and_replace():
    s = Student("Ola", grades=[5, 4])
    assert asdict(s) == {"name": "Ola", "group": "КН-21", "grades": [5, 4]}
    s2 = replace(s, group="КН-22")
    assert s2.group == "КН-22" and s2.name == "Ola" and s.group == "КН-21"


def test_default_group_and_independent_grades():
    a, b = Student("A"), Student("B")
    a.grades.append(5)
    assert a.group == "КН-21" and b.grades == []


def test_average():
    assert Student("A", grades=[4, 5]).average() == 4.5
    assert Student("A").average() == 0.0
