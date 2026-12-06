import pytest
from lab5.shapes import Shape, Rectangle, Square


def test_rectangle_area():
    assert Rectangle(3, 4).area() == 12


def test_square_area():
    assert Square(5).area() == 25


def test_square_calls_rectangle_init_with_equal_sides():
    s = Square(7)
    assert (s.width, s.height) == (7, 7)
    assert s.side == 7


def test_square_inherits_perimeter():
    assert Square(2).perimeter() == 8


def test_isinstance_chain():
    s = Square(2)
    assert isinstance(s, Rectangle) and isinstance(s, Shape)


def test_rectangle_is_not_square():
    assert not isinstance(Rectangle(2, 3), Square)


def test_mro():
    assert Square.__mro__[:3] == (Square, Rectangle, Shape)


def test_shape_area_not_implemented():
    with pytest.raises(NotImplementedError):
        Shape().area()


def test_float_sides():
    assert Rectangle(0.5, 4).area() == pytest.approx(2.0)


@pytest.mark.parametrize("bad", [0, -1, "a", None, float("inf")])
def test_square_invalid_side(bad):
    with pytest.raises(ValueError):
        Square(bad)


def test_rectangle_invalid_height():
    with pytest.raises(ValueError):
        Rectangle(3, 0)
