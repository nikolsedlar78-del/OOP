import pytest

from oop_tasks2 import Date


def test_from_string():
    d = Date.from_string("2024-02-29")
    assert (d.year, d.month, d.day) == (2024, 2, 29)
    assert str(d) == "2024-02-29"


@pytest.mark.parametrize(
    "year, expected",
    [(2000, True), (1900, False), (2024, True), (2023, False), (2100, False)],
)
def test_is_leap(year, expected):
    assert Date.is_leap(year) is expected


def test_days_in_month():
    assert Date(2024, 2, 1).days_in_month() == 29
    assert Date(2023, 2, 1).days_in_month() == 28
    assert Date(2023, 4, 1).days_in_month() == 30
    assert Date(2023, 12, 31).days_in_month() == 31


def test_last_day_boundary():
    assert Date(2023, 4, 30).day == 30
    with pytest.raises(ValueError):
        Date(2023, 4, 31)


@pytest.mark.parametrize(
    "text",
    ["2023-02-29", "2024-13-01", "2024-00-10", "24-1-1", "2024/01/01", "", "abcd-ef-gh"],
)
def test_from_string_invalid_values(text):
    with pytest.raises(ValueError):
        Date.from_string(text)


def test_invalid_types():
    with pytest.raises(TypeError):
        Date.from_string(20240101)
    with pytest.raises(TypeError):
        Date("2024", 1, 1)
    with pytest.raises(TypeError):
        Date.is_leap("2024")


def test_objects_are_independent():
    a, b = Date(2024, 1, 1), Date(2024, 1, 1)
    a.day = 15
    assert b.day == 1
