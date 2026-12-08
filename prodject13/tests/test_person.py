import pytest

from oop_tasks2 import Person


def test_from_full_name():
    p = Person.from_full_name("Іван Коваль")
    assert (p.first_name, p.last_name) == ("Іван", "Коваль")


def test_full_name_and_initials():
    p = Person("Іван", "Коваль")
    assert p.full_name() == "Іван Коваль"
    assert p.initials() == "І.К."


def test_initials_are_uppercased():
    assert Person("іван", "коваль").initials() == "І.К."


def test_extra_spaces_are_ignored():
    p = Person.from_full_name("  Іван    Коваль ")
    assert p.full_name() == "Іван Коваль"


@pytest.mark.parametrize("bad", ["Іван", "", "   ", "Іван Петрович Коваль"])
def test_from_full_name_wrong_word_count(bad):
    with pytest.raises(ValueError):
        Person.from_full_name(bad)


def test_empty_parts():
    with pytest.raises(ValueError):
        Person("", "Коваль")
    with pytest.raises(ValueError):
        Person("Іван", "  ")


def test_invalid_types():
    with pytest.raises(TypeError):
        Person(1, "Коваль")
    with pytest.raises(TypeError):
        Person.from_full_name(None)


def test_objects_are_independent():
    a = Person("Іван", "Коваль")
    b = Person.from_full_name("Іван Коваль")
    a.first_name = "Петро"
    assert b.first_name == "Іван"
