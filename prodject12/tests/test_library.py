import pytest

from oop_tasks import Book, Library


@pytest.fixture
def lib():
    library = Library()
    library.add(Book("Кобзар", "Шевченко", 200))
    library.add(Book("Гайдамаки", "Шевченко", 120))
    library.add(Book("Intermezzo", "Коцюбинський", 80))
    return library


def test_add_and_len(lib):
    assert len(lib) == 3


def test_find_by_author(lib):
    titles = [b.title for b in lib.find("Шевченко")]
    assert titles == ["Кобзар", "Гайдамаки"]


def test_find_ignores_case_and_spaces(lib):
    assert len(lib.find("  шевченко ")) == 2


def test_find_unknown_author_returns_empty_list(lib):
    assert lib.find("Невідомий") == []


def test_total_pages(lib):
    assert lib.total_pages() == 400


def test_longest(lib):
    assert lib.longest().title == "Кобзар"


def test_empty_library():
    empty = Library()
    assert empty.total_pages() == 0
    assert empty.longest() is None
    assert empty.find("Будь-хто") == []


def test_add_non_book():
    with pytest.raises(TypeError):
        Library().add("Кобзар")


def test_find_invalid_type(lib):
    with pytest.raises(TypeError):
        lib.find(123)


def test_objects_are_independent():
    a, b = Library(), Library()
    a.add(Book("Кобзар", "Шевченко", 200))
    assert len(b) == 0
