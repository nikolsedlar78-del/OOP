import pytest
from task_9_2 import ValidationError, collect_errors, validate_user

GOOD = {"name": "Ola", "age": 20, "email": "a@b.c"}


def test_valid_user_passes():
    validate_user(GOOD)
    assert collect_errors(GOOD) == []


@pytest.mark.parametrize("age", [0, 150])
def test_age_boundaries_ok(age):
    validate_user({**GOOD, "age": age})


@pytest.mark.parametrize("age", [-1, 151, "20", None, True])
def test_bad_age(age):
    with pytest.raises(ValidationError) as info:
        validate_user({**GOOD, "age": age})
    assert info.value.field == "age"


def test_empty_name_and_bad_email():
    with pytest.raises(ValidationError) as info:
        validate_user({**GOOD, "name": "  "})
    assert info.value.field == "name"
    with pytest.raises(ValidationError) as info:
        validate_user({**GOOD, "email": "abc"})
    assert info.value.field == "email"


def test_first_error_is_raised():
    with pytest.raises(ValidationError) as info:
        validate_user({"name": "", "age": 999, "email": "x"})
    assert info.value.field == "name"


def test_collect_all_errors():
    errs = collect_errors({"name": "", "age": 999, "email": "x"})
    assert [e.field for e in errs] == ["name", "age", "email"]
    assert collect_errors({}) != []
