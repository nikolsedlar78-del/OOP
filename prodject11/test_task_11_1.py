import pytest
from datetime import date

from task_11_1 import (Book, BookAlreadyLentError, BookNotFoundError,
                       BookNotLentError, Library, LibraryError, Reader,
                       ReaderNotRegisteredError)


@pytest.fixture
def lib():
    l = Library()
    l.add_book(Book("111", "Python"))
    l.register(Reader(1, "Ola"))
    return l


def test_lend_ok(lib):
    loan = lib.lend("111", 1, when=date(2026, 1, 1))
    assert loan.is_active and loan.reader.name == "Ola"
    assert lib.is_lent("111") and lib.loans == (loan,)


def test_unknown_book(lib):
    with pytest.raises(BookNotFoundError) as e:
        lib.lend("999", 1)
    assert e.value.isbn == "999"


def test_unregistered_reader(lib):
    with pytest.raises(ReaderNotRegisteredError) as e:
        lib.lend("111", 42)
    assert e.value.reader_id == 42


def test_already_lent_then_returned_can_lend_again(lib):
    lib.register(Reader(2, "Ivan"))
    lib.lend("111", 1)
    with pytest.raises(BookAlreadyLentError):
        lib.lend("111", 2)
    lib.return_book("111", when=date(2026, 2, 1))
    assert not lib.is_lent("111")
    lib.lend("111", 2)
    assert len(lib.loans) == 2


def test_return_not_lent(lib):
    with pytest.raises(BookNotLentError):
        lib.return_book("111")


def test_all_errors_share_base_and_journal_is_readonly(lib):
    with pytest.raises(LibraryError):
        lib.lend("999", 1)
    with pytest.raises(AttributeError):
        lib.loans.append(1)
    with pytest.raises(ValueError):
        lib.add_book(Book("111", "dup"))
