import pytest

from oop_tasks import Student


def test_average_and_best():
    s = Student("Шевченко", [80, 90, 100])
    assert s.average() == 90
    assert s.best() == 100


def test_add_grade():
    s = Student("Шевченко")
    s.add_grade(75)
    s.add_grade(85)
    assert s.grades == [75, 85]
    assert s.average() == 80


def test_has_debt_boundary_60():
    assert not Student("Іваненко", [60, 70]).has_debt()
    assert Student("Іваненко", [59, 100]).has_debt()


def test_empty_grades():
    s = Student("Іваненко")
    assert s.average() is None
    assert s.best() is None
    assert not s.has_debt()


@pytest.mark.parametrize("grade", [-1, 101])
def test_grade_out_of_range(grade):
    with pytest.raises(ValueError):
        Student("Іваненко").add_grade(grade)


def test_grade_invalid_type():
    with pytest.raises(TypeError):
        Student("Іваненко").add_grade("90")


def test_empty_surname():
    with pytest.raises(ValueError):
        Student("")


def test_objects_are_independent():
    a, b = Student("А"), Student("Б")
    a.add_grade(50)
    assert b.grades == []


def test_constructor_does_not_share_list():
    source = [70, 80]
    s = Student("Іваненко", source)
    source.append(10)
    assert s.grades == [70, 80]
