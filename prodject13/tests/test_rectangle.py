import pytest

from oop_tasks import Rectangle


def test_area_and_perimeter():
    r = Rectangle(3, 4)
    assert r.area() == 12
    assert r.perimeter() == 14


def test_is_square():
    assert Rectangle(5, 5).is_square()
    assert not Rectangle(5, 6).is_square()


def test_float_sides():
    r = Rectangle(1.5, 2)
    assert r.area() == 3.0
    assert r.perimeter() == 7.0


@pytest.mark.parametrize("w, h", [(0, 5), (5, 0), (-1, 3), (3, -1)])
def test_non_positive_sides(w, h):
    with pytest.raises(ValueError):
        Rectangle(w, h)


def test_invalid_type():
    with pytest.raises(TypeError):
        Rectangle("3", 4)
    with pytest.raises(TypeError):
        Rectangle(3, None)


def test_objects_are_independent():
    a, b = Rectangle(2, 3), Rectangle(2, 3)
    a.width = 10
    assert b.area() == 6
