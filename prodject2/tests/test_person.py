import pytest

from oop_tasks import Person


def test_full_name():
    assert Person("Іван", "Коваль").full_name() == "Іван Коваль"


def test_initials():
    assert Person("Іван", "Коваль").initials() == "І.К."


def test_from_full_name():
    p = Person.from_full_name("Марія Шевченко")
    assert (p.first_name, p.last_name) == ("Марія", "Шевченко")


def test_from_full_name_extra_spaces():
    assert Person.from_full_name("  Іван   Коваль ").full_name() == "Іван Коваль"


def test_initials_uppercase_for_lowercase_names():
    assert Person("іван", "коваль").initials() == "І.К."


def test_single_letter_names():
    assert Person("А", "Б").initials() == "А.Б."


def test_from_full_name_wrong_word_count():
    for bad in ("Іван", "", "Іван Петрович Коваль"):
        with pytest.raises(ValueError):
            Person.from_full_name(bad)


def test_empty_parts_rejected():
    with pytest.raises(ValueError):
        Person("", "Коваль")
    with pytest.raises(ValueError):
        Person("Іван", "  ")


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Person(1, "Коваль")
    with pytest.raises(TypeError):
        Person.from_full_name(None)
