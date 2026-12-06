import pytest

from oop_tasks import Date


def test_creation():
    d = Date(2024, 3, 15)
    assert (d.year, d.month, d.day) == (2024, 3, 15)


def test_from_string():
    d = Date.from_string("2023-12-31")
    assert (d.year, d.month, d.day) == (2023, 12, 31)


def test_str_roundtrip():
    assert str(Date.from_string("2024-02-05")) == "2024-02-05"


def test_is_leap():
    assert Date.is_leap(2024) is True
    assert Date.is_leap(2023) is False
    assert Date.is_leap(1900) is False
    assert Date.is_leap(2000) is True


def test_days_in_month():
    assert Date(2023, 1, 1).days_in_month() == 31
    assert Date(2023, 4, 1).days_in_month() == 30
    assert Date(2023, 2, 1).days_in_month() == 28


def test_february_leap_year():
    assert Date(2024, 2, 29).days_in_month() == 29


def test_boundary_days():
    assert Date(2023, 12, 31).day == 31
    with pytest.raises(ValueError):
        Date(2023, 2, 29)
    with pytest.raises(ValueError):
        Date(2023, 4, 31)


def test_invalid_month_day_year():
    with pytest.raises(ValueError):
        Date(2023, 13, 1)
    with pytest.raises(ValueError):
        Date(2023, 1, 0)
    with pytest.raises(ValueError):
        Date(0, 1, 1)


def test_from_string_bad_format():
    for bad in ("2023/01/01", "2023-1-1", "abc", "2023-02-30"):
        with pytest.raises(ValueError):
            Date.from_string(bad)
    with pytest.raises(TypeError):
        Date.from_string(20230101)
