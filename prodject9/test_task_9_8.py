import pytest
from task_9_8 import Interval, InvariantError


def test_normal_operations():
    i = Interval(1, 5)
    i.shift(2)
    assert (i.lo, i.hi) == (3, 7)
    i.widen(1)
    assert (i.lo, i.hi) == (2, 8)
    i.set_lo(4)
    assert (i.lo, i.hi) == (4, 8)


def test_boundary_degenerate_interval_ok():
    i = Interval(3, 3)
    i.set_lo(3)
    i.widen(0)
    assert (i.lo, i.hi) == (3, 3)


def test_constructor_violation():
    with pytest.raises(InvariantError) as info:
        Interval(5, 1)
    assert (info.value.lo, info.value.hi) == (5, 1)


def test_widen_negative_too_much_leaves_object_unchanged():
    i = Interval(0, 4)
    with pytest.raises(InvariantError):
        i.widen(-3)
    assert (i.lo, i.hi) == (0, 4)


def test_set_lo_violation_unchanged():
    i = Interval(0, 4)
    with pytest.raises(InvariantError):
        i.set_lo(10)
    assert (i.lo, i.hi) == (0, 4)


def test_widen_exactly_to_point():
    i = Interval(0, 4)
    i.widen(-2)
    assert (i.lo, i.hi) == (2, 2)
