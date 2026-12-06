import pytest
from lab5.people import Person, Student, Teacher, students_only


def test_person_info():
    assert Person("Koval", 40).info() == "Koval, 40 y.o."


def test_student_info_extends_base():
    assert Student("Shevchenko", 19, "KN-21").info() == "Shevchenko, 19 y.o., group KN-21"


def test_teacher_info_extends_base():
    assert Teacher("Franko", 50, "Math").info() == "Franko, 50 y.o., dept. Math"


def test_students_only_filters():
    s1, s2 = Student("A", 18, "G1"), Student("B", 19, "G2")
    people = [s1, Teacher("T", 40, "D"), Person("P", 30), s2]
    assert students_only(people) == [s1, s2]


def test_students_only_empty():
    assert students_only([]) == []


def test_students_only_no_students():
    assert students_only([Person("P", 30), Teacher("T", 40, "D")]) == []


@pytest.mark.parametrize("obj", [Student("A", 18, "G"), Teacher("T", 40, "D")])
def test_isinstance_person(obj):
    assert isinstance(obj, Person)


def test_teacher_is_not_student():
    assert not isinstance(Teacher("T", 40, "D"), Student)


@pytest.mark.parametrize("age", [0, 150])
def test_age_boundaries_ok(age):
    assert Person("X", age).age == age


@pytest.mark.parametrize("age", [-1, 151, 20.5, "20", None, True])
def test_invalid_age(age):
    with pytest.raises(ValueError):
        Person("X", age)


def test_invalid_surname():
    with pytest.raises(ValueError):
        Person("", 20)


def test_invalid_group_and_department():
    with pytest.raises(ValueError):
        Student("A", 18, "")
    with pytest.raises(ValueError):
        Teacher("T", 40, None)
