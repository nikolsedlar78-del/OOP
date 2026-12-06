import math
import pytest
from lab6.shapes import Shape, Circle, Rectangle, Triangle, total_area, largest, sort_by_area


def test_circle():
    c = Circle(2)
    assert c.area() == pytest.approx(math.pi * 4)
    assert c.perimeter() == pytest.approx(4 * math.pi)


def test_rectangle():
    r = Rectangle(3, 4)
    assert r.area() == 12 and r.perimeter() == 14


def test_triangle_3_4_5():
    t = Triangle(3, 4, 5)
    assert t.area() == pytest.approx(6) and t.perimeter() == 12


def test_total_area_mixed():
    shapes = [Circle(1), Rectangle(2, 3), Triangle(3, 4, 5)]
    assert total_area(shapes) == pytest.approx(math.pi + 12)


def test_total_area_empty():
    assert total_area([]) == 0


def test_largest():
    shapes = [Circle(1), Rectangle(2, 4), Triangle(3, 4, 5)]
    assert largest(shapes) is shapes[1]


def test_largest_empty():
    with pytest.raises(ValueError):
        largest([])


def test_largest_single():
    c = Circle(1)
    assert largest([c]) is c


def test_sort_by_area():
    a, b, c = Rectangle(1, 1), Rectangle(2, 2), Rectangle(3, 3)
    shapes = [b, c, a]
    assert sort_by_area(shapes) == [a, b, c]
    assert sort_by_area(shapes, reverse=True) == [c, b, a]
    assert shapes == [b, c, a]  # оригінал не змінено


def test_sort_empty():
    assert sort_by_area([]) == []


def test_all_are_shapes_polymorphically():
    assert all(isinstance(s, Shape) for s in [Circle(1), Rectangle(1, 1), Triangle(3, 4, 5)])


def test_duck_typed_object_works_in_client_functions():
    class Stub:
        def area(self):
            return 7
    assert total_area([Stub()]) == 7


def test_base_not_implemented():
    with pytest.raises(NotImplementedError):
        Shape().area()
    with pytest.raises(NotImplementedError):
        Shape().perimeter()


@pytest.mark.parametrize("bad", [0, -1, "a", None, float("nan")])
def test_circle_invalid(bad):
    with pytest.raises(ValueError):
        Circle(bad)


def test_rectangle_invalid():
    with pytest.raises(ValueError):
        Rectangle(1, 0)


@pytest.mark.parametrize("sides", [(1, 2, 3), (1, 1, 5), (0, 1, 1)])
def test_triangle_invalid(sides):
    with pytest.raises(ValueError):
        Triangle(*sides)
