import gc
import weakref
import pytest
from lab8.library import Book, Library, Reader


@pytest.fixture
def books():
    return [Book("Kobzar", "Shevchenko"), Book("Zakhar Berkut", "Franko")]


def test_borrow_moves_book_to_reader(books):
    lib, r = Library("City", books), Reader("Ann")
    book = r.borrow(lib, "Kobzar")
    assert book is books[0]
    assert r.books() == (books[0],) and not lib.has("Kobzar") and len(lib) == 1


def test_give_back_returns_book_to_library(books):
    lib, r = Library("City", books), Reader("Ann")
    r.borrow(lib, "Kobzar")
    r.give_back(lib, "Kobzar")
    assert lib.has("Kobzar") and r.books() == ()


def test_borrow_missing_book(books):
    with pytest.raises(KeyError):
        Reader("Ann").borrow(Library("City", books), "Unknown")


def test_borrow_same_book_twice_fails(books):
    lib, r = Library("City", books), Reader("Ann")
    r.borrow(lib, "Kobzar")
    with pytest.raises(KeyError):
        Reader("Bob").borrow(lib, "Kobzar")


def test_give_back_book_reader_does_not_have(books):
    with pytest.raises(KeyError):
        Reader("Ann").give_back(Library("City", books), "Kobzar")


def test_books_survive_library_destruction(books):
    lib = Library("City", books)
    lib_ref = weakref.ref(lib)
    del lib
    gc.collect()
    assert lib_ref() is None                      # бібліотеки більше немає
    assert [b.title for b in books] == ["Kobzar", "Zakhar Berkut"]  # книги живуть


def test_borrowed_book_survives_library_destruction(books):
    lib, r = Library("City", books), Reader("Ann")
    r.borrow(lib, "Kobzar")
    del lib
    gc.collect()
    assert r.books()[0].title == "Kobzar"


def test_book_can_move_to_another_library(books):
    lib1, lib2, r = Library("A", books), Library("B"), Reader("Ann")
    r.borrow(lib1, "Kobzar")
    r.give_back(lib2, "Kobzar")
    assert lib2.has("Kobzar") and not lib1.has("Kobzar")


def test_books_returns_tuple_copy(books):
    lib = Library("City", books)
    snapshot = lib.books()
    assert isinstance(snapshot, tuple)
    lib.take("Kobzar")
    assert len(snapshot) == 2 and len(lib) == 1


def test_empty_library_boundary():
    lib = Library("Empty")
    assert len(lib) == 0 and lib.books() == () and not lib.has("x")


def test_add_same_object_twice_rejected(books):
    lib = Library("City", books)
    with pytest.raises(ValueError):
        lib.add(books[0])


def test_add_rejects_non_book():
    with pytest.raises(TypeError):
        Library("City").add("Kobzar")


def test_borrow_requires_library():
    with pytest.raises(TypeError):
        Reader("Ann").borrow("library", "Kobzar")


def test_invalid_data():
    with pytest.raises(ValueError):
        Book("", "A")
    with pytest.raises(ValueError):
        Book("T", None)
    with pytest.raises(ValueError):
        Library("")
    with pytest.raises(ValueError):
        Reader("  ")
