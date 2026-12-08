import pytest
from task_9_10 import (AppError, BatchError, NotFoundError, Repository,
                       UserNotFoundError, UserService, process_all)


def test_repository_get_and_not_found():
    repo = Repository({1: "Ola"})
    assert repo.get(1) == "Ola"
    with pytest.raises(NotFoundError) as info:
        repo.get(2)
    assert info.value.id == 2


def test_service_ok():
    assert UserService(Repository({1: "Ola"})).get_user(1) == "Ola"


def test_service_translates_with_chain():
    svc = UserService(Repository())
    with pytest.raises(UserNotFoundError) as info:
        svc.get_user(42)
    assert info.value.user_id == 42
    assert isinstance(info.value.__cause__, NotFoundError)
    assert isinstance(info.value.__cause__.__cause__, KeyError)


def test_process_all_success_and_empty():
    assert process_all([1, 2, 3], lambda x: x * 2) == [2, 4, 6]
    assert process_all([], lambda x: x) == []


def test_process_all_collects_all_errors():
    def fn(x):
        return 10 // x

    with pytest.raises(BatchError) as info:
        process_all([1, 0, 5, 0], fn)
    assert [item for item, _ in info.value.errors] == [0, 0]
    assert all(isinstance(e, ZeroDivisionError) for _, e in info.value.errors)


def test_all_derive_from_app_error():
    for exc in (NotFoundError(1), UserNotFoundError(1), BatchError([])):
        assert isinstance(exc, AppError)
