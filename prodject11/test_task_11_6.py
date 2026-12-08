import pytest
from dataclasses import FrozenInstanceError

from task_11_6 import (LegacyRectangle, LegacySquare, Rectangle, Shape,
                       Square, legacy_stretch, stretch, total_area)


def test_legacy_violates_lsp():
    assert legacy_stretch(LegacyRectangle(1, 1)) == 20
    assert legacy_stretch(LegacySquare(1)) != 20   # 16 — підстановка зламана


def test_stretch_area_is_20_and_original_unchanged():
    r = Rectangle(1, 1)
    assert stretch(r).area() == 20
    assert r == Rectangle(1, 1)


def test_square_not_accepted_by_stretch():
    with pytest.raises(TypeError):
        stretch(Square(2))


def test_total_area_works_for_any_shape():
    shapes = [Rectangle(2, 3), Square(2)]
    assert all(isinstance(s, Shape) for s in shapes)
    assert total_area(shapes) == 10
    assert total_area([]) == 0


def test_immutability_and_validation():
    with pytest.raises(FrozenInstanceError):
        Rectangle(1, 2).width = 3
    with pytest.raises(ValueError):
        Square(0)
    with pytest.raises(ValueError):
        Rectangle(-1, 2)
