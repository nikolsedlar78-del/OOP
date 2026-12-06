import pytest

from oop_tasks import Book


def test_read_regular():
    b = Book("Кобзар", "Шевченко", 200)
    assert b.read(50) == 50
    assert b.current_page == 50
    assert b.progress() == 25


def test_read_not_beyond_last_page():
    b = Book("Кобзар", "Шевченко", 100)
    assert b.read(150) == 100
    assert b.current_page == 100
    assert b.is_finished()


def test_read_zero_pages():
    b = Book("Кобзар", "Шевченко", 100)
    assert b.read(0) == 0
    assert b.progress() == 0
    assert not b.is_finished()


def test_read_after_finished():
    b = Book("Кобзар", "Шевченко", 10)
    b.read(10)
    assert b.read(5) == 0
    assert b.progress() == 100


def test_read_negative():
    with pytest.raises(ValueError):
        Book("Кобзар", "Шевченко", 100).read(-1)


def test_read_invalid_type():
    with pytest.raises(TypeError):
        Book("Кобзар", "Шевченко", 100).read("5")


@pytest.mark.parametrize("pages", [0, -10])
def test_invalid_pages(pages):
    with pytest.raises(ValueError):
        Book("Кобзар", "Шевченко", pages)


def test_empty_title_or_author():
    with pytest.raises(ValueError):
        Book("", "Шевченко", 100)
    with pytest.raises(ValueError):
        Book("Кобзар", "  ", 100)


def test_objects_are_independent():
    a = Book("А", "Автор", 100)
    b = Book("Б", "Автор", 100)
    a.read(40)
    assert b.current_page == 0
