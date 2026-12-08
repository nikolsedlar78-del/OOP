import pytest
from task_9_4 import Flaky, RetryError, retry


def test_success_first_try():
    f = Flaky(0)
    assert retry(f, 3) == "ok"
    assert f.calls == 1


def test_success_on_last_attempt_boundary():
    f = Flaky(2)
    assert retry(f, 3, (ConnectionError,)) == "ok"
    assert f.calls == 3


def test_retry_error_collects_all():
    f = Flaky(5)
    with pytest.raises(RetryError) as info:
        retry(f, 3, (ConnectionError,))
    assert len(info.value.errors) == 3
    assert all(isinstance(e, ConnectionError) for e in info.value.errors)
    assert f.calls == 3


def test_other_exceptions_not_caught():
    f = Flaky(1, exc=KeyError)
    with pytest.raises(KeyError):
        retry(f, 3, (ConnectionError,))


def test_invalid_attempts():
    with pytest.raises(ValueError):
        retry(lambda: 1, 0)
