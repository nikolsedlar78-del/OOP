import pytest
from lab5.mixins import ReprMixin, EqMixin, Point, Book


def test_point_repr():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_book_repr():
    assert repr(Book("Kobzar", "Shevchenko", 1840)) == "Book(title='Kobzar', author='Shevchenko', year=1840)"


def test_point_eq_same_values():
    assert Point(1, 2) == Point(1, 2)


def test_point_neq_different_values():
    assert Point(1, 2) != Point(2, 1)


def test_book_eq():
    assert Book("A", "B", 2000) == Book("A", "B", 2000)
    assert Book("A", "B", 2000) != Book("A", "B", 2001)


def test_different_classes_not_equal():
    class Other(EqMixin):
        def __init__(self):
            self.x, self.y = 1, 2
    assert Point(1, 2) != Other()


def test_eq_with_non_object_returns_false():
    assert Point(1, 2) != (1, 2)
    assert Point(1, 2) != None  # noqa: E711


def test_hash_consistent_with_eq():
    assert hash(Point(1, 2)) == hash(Point(1, 2))
    assert len({Point(1, 2), Point(1, 2), Point(3, 4)}) == 2


@pytest.mark.parametrize("obj", [Point(0, 0), Book("A", "B", 1)])
def test_isinstance_mixins(obj):
    assert isinstance(obj, ReprMixin) and isinstance(obj, EqMixin)


def test_mro_contains_mixins_in_order():
    assert Point.__mro__[1:3] == (ReprMixin, EqMixin)


def test_zero_point_boundary():
    assert Point(0, 0) == Point(0.0, 0.0)


@pytest.mark.parametrize("x,y", [("a", 1), (1, None), (True, 1)])
def test_point_invalid(x, y):
    with pytest.raises(ValueError):
        Point(x, y)


def test_book_invalid():
    with pytest.raises(ValueError):
        Book("", "B", 2000)
    with pytest.raises(ValueError):
        Book("A", "B", -1)
    with pytest.raises(ValueError):
        Book("A", "B", "2000")
