import pytest

from oop_tasks import Point


def test_distance_to_regular():
    assert Point(0, 0).distance_to(Point(3, 4)) == 5


def test_distance_to_same_point_is_zero():
    p = Point(2, 7)
    assert p.distance_to(Point(2, 7)) == 0


def test_move_changes_coordinates():
    p = Point(1, 1)
    p.move(2, -3)
    assert (p.x, p.y) == (3, -2)


def test_is_origin():
    assert Point().is_origin()
    assert not Point(0, 1).is_origin()


def test_move_back_to_origin():
    p = Point(5, 5)
    p.move(-5, -5)
    assert p.is_origin()


def test_invalid_coordinates():
    with pytest.raises(TypeError):
        Point("a", 1)
    with pytest.raises(TypeError):
        Point(True, 1)


def test_distance_to_non_point():
    with pytest.raises(TypeError):
        Point(0, 0).distance_to((1, 1))


def test_objects_are_independent():
    a, b = Point(1, 1), Point(1, 1)
    a.move(10, 10)
    assert (b.x, b.y) == (1, 1)
