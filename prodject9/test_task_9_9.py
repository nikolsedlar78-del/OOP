import pytest
from task_9_9 import Result, ResultError, UnwrapError, parse_int, safe_div


def test_ok_basics():
    r = Result.ok(5)
    assert r.is_ok() and r.unwrap() == 5 and r.unwrap_or(0) == 5
    assert r.map(lambda x: x * 2).unwrap() == 10


def test_err_basics():
    r = Result.err("bad")
    assert not r.is_ok()
    assert r.unwrap_or(7) == 7
    assert r.map(lambda x: x * 2) is r


def test_unwrap_err_raises_with_attribute():
    with pytest.raises(UnwrapError) as info:
        Result.err("bad").unwrap()
    assert info.value.error == "bad"
    assert isinstance(info.value, ResultError)


def test_safe_div():
    assert safe_div(6, 3).unwrap() == 2
    assert safe_div(0, 5).unwrap() == 0
    r = safe_div(1, 0)
    assert not r.is_ok() and isinstance(r.error, ZeroDivisionError)


@pytest.mark.parametrize("s,v", [("42", 42), ("-7", -7), (" 3 ", 3)])
def test_parse_int_ok(s, v):
    assert parse_int(s).unwrap() == v


@pytest.mark.parametrize("s", ["", "abc", "1.5", None])
def test_parse_int_err(s):
    r = parse_int(s)
    assert not r.is_ok() and isinstance(r.error, ValueError)
    with pytest.raises(UnwrapError):
        r.unwrap()


def test_chain():
    assert parse_int("10").map(lambda x: x + 1).unwrap() == 11
    assert parse_int("x").map(lambda x: x + 1).unwrap_or(-1) == -1
